"""
we are going to define python classes that specify the type of data that we want our API to accept and to return,
this is important as it automatically allows fastapi to do some data validation and serialization for us,
so we do not have to write a lot of code to validate the data that is sent to our API and to serialize the data
that is returned from our API
"""

from typing import Optional, List, Dict
from datetime import datetime
from pydantic import BaseModel


class StoryOptionsSchema(BaseModel):
    text: str
    node_id: Optional[int] = None


class StoryNodeBase(BaseModel):
    content: str
    is_ending: bool = False
    is_winning_ending: bool = False


class CompleteStoryNodeResponse(StoryNodeBase):
    """this is the response that we will send back to the client when they request a story node"""

    id: int
    options: List[StoryOptionsSchema] = []

    class Config:
        from_attributes = True


class StoryBase(BaseModel):
    title: str
    session_id: Optional[str] = None

    class Config:
        from_attributes = True


class CreateStoryRequest(BaseModel):
    """this is the request that we will accept from the client when they want to create a new story"""

    theme: str


class CompleteStoryResponse(StoryBase):
    """this is the response that we will send back to the client when they request a story"""

    id: int
    created_at: datetime
    root_node: CompleteStoryNodeResponse
    all_nodes: Dict[int, CompleteStoryNodeResponse]

    # we can specify the attributes that we want to have here
    class Config:
        from_attributes = True
