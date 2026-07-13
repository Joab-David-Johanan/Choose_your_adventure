import uuid
from typing import Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Cookie, Response, BackgroundTasks
from sqlalchemy.orm import Session

from db.database import get_db, SessionLocal
from models.story import Story, StoryNode
from models.job import StoryJob
from schemas.story import (
    CompleteStoryResponse,
    CompleteStoryNodeResponse,
    CreateStoryRequest,
)
from schemas.job import StoryJobResponse
from core.story_generator import StoryGenerator

# these routers allow us write different endpoints in different files and different API prefixes for them
# we already have backend_url/api
# for this particular router, we will have backend_url/api/stories
router = APIRouter(prefix="/stories", tags=["stories"])


def get_session_id(session_id: Optional[str] = Cookie(None)) -> str:
    """
    Get the session ID from the cookie.
    If the session ID is not present, generate a new one and set it in the cookie.
    """
    if session_id is None:
        session_id = str(uuid.uuid4())
    return session_id


@router.post("/create", response_model=StoryJobResponse)
def create_story(
    request: CreateStoryRequest,
    background_tasks: BackgroundTasks,
    response: Response,
    db: Session = Depends(get_db),
    session_id: str = Depends(get_session_id),
):
    """
    Create a new story and return the job ID.
    The story will be generated in the background.
    """
    response.set_cookie(key="session_id", value=session_id, httponly=True)

    job_id = str(uuid.uuid4())
    job = StoryJob(
        job_id=job_id,
        session_id=session_id,
        theme=request.theme,
        status="pending",
        created_at=datetime.now(),
    )
    db.add(job)
    db.commit()
    db.refresh(job)

    # add background task to generate the story
    background_tasks.add_task(
        generate_story_task, job_id=job_id, session_id=session_id, theme=request.theme
    )

    return job


def generate_story_task(job_id: str, session_id: str, theme: str):
    """
    Background task to generate a story.
    This function will be called in the background after the job is created.
    """

    # we need to create a new database session for the background task because we have to wait for the table to be created
    # and we have this weird synchronization issue with the database session, so we will create a new session for the background task
    db = SessionLocal()

    try:
        job = db.query(StoryJob).filter(StoryJob.job_id == job_id).first()

        if not job:
            return

        try:
            job.status = "in_progress"
            db.commit()

            # Generate the story using the LLM
            story = StoryGenerator.generate_story(db, session_id=session_id, theme=theme)

            # Update story id
            job.story_id = story.id

            job.status = "completed"
            job.completed_at = datetime.now()
            db.commit()

        except Exception as e:
            job.status = "failed"
            job.completed_at = datetime.now()
            job.error = str(e)
            db.commit()

    finally:
        db.close()


@router.get("/{story_id}/complete", response_model=CompleteStoryResponse)
def get_complete_story(story_id: int, db: Session = Depends(get_db)):
    story = db.query(Story).filter(Story.id == story_id).first()
    if not story:
        raise HTTPException(status_code=404, detail="Story not found")

    # here we parse the story before we send it to the client
    complete_story = build_complete_story_tree(db, story)
    return complete_story


def build_complete_story_tree(db: Session, story: Story) -> CompleteStoryResponse:
    """
    Here we parse the story into a format we can return to the client
    """
    nodes = db.query(StoryNode).filter(StoryNode.story_id == story.id).all()

    node_dict = {}

    for node in nodes:
        node_response = CompleteStoryNodeResponse(
            id=node.id,
            content=node.content,
            is_ending=node.is_ending,
            is_winning_ending=node.is_winning_ending,
            options=node.options,
        )
        node_dict[node.id] = node_response

    root_node = next((node for node in nodes if node.is_root), None)
    if not root_node:
        raise HTTPException(status_code=500, detail="Root node not found")

    return CompleteStoryResponse(
        id=story.id,
        title=story.title,
        session_id=story.session_id,
        created_at=story.created_at,
        root_node=node_dict[root_node.id],
        all_nodes=node_dict,
    )
