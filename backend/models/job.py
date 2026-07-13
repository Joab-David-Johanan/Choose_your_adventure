"""represents the status of creating a story, stories take a while to create so we need to keep track of the status of the story creation
process, job represents the intent to make a story"""

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func

from db.database import base


class StoryJob(base):
    __tablename__ = "story_jobs"

    id = Column(Integer, primary_key=True, index=True)

    # we want to have longer value that is a string rather than just a numeric id
    job_id = Column(String, index=True, unique=True)
    session_id = Column(String, index=True)
    theme = Column(String)
    status = Column(String)

    # nullable=True means that the story_id can be null, because when we first create a job we do not have a story yet,
    # so we will set the story_id to null and then when the story is created we will update the job with the story_id
    story_id = Column(Integer, nullable=True)
    error = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    completed_at = Column(DateTime(timezone=True), nullable=True)
