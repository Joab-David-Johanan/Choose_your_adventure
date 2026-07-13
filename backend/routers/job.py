from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from db.database import get_db
from models.job import StoryJob
from schemas.job import StoryJobResponse

router = APIRouter(prefix="/jobs", tags=["jobs"])


# database model contains the table with different columns and their corresponding types they are supposed to have
# schemas perform the type checking to ensure that the data we are sending and receiving from the client is in the correct format and type
# Here, StoryJob is the database model and StoryJobResponse is the schema that we will use to send the response back to the client
# StoryJob includes the table with the columns and their types
# while StoryJobResponse includes the fields that we will send back to the client in the response
# If there is a mismatch between the database model and the schema,
# we will get an error when we try to send the response back to the client or null values will be sent back to the client instead of the actual values from the database
@router.get("/{job_id}", response_model=StoryJobResponse)
def get_job_status(job_id: str, db: Session = Depends(get_db)):
    """
    Get the status of a story generation job by job ID.
    """

    job = db.query(StoryJob).filter(StoryJob.job_id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return job
