"""contains pyandantic models that we need for loading in our LLM data"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class StoryOptionLLM(BaseModel):
    """Pydantic model for a story option"""

    text: str = Field(..., description="The text of the story option shown to the user")
    nextNode: Dict[str, Any] = Field(..., description="The next node content and its options")


class StoryNodeLLM(BaseModel):
    """Pydantic model for a story node"""

    content: str = Field(..., description="The main content of the story node")
    isEnding: bool = Field(..., description="Whether this node is an ending node")
    isWinningEnding: bool = Field(..., description="Whether this node is a winning ending node")
    options: Optional[List[StoryOptionLLM]] = Field(
        default=None,
        description="The list of options available at this story node",
    )


class StoryLLM(BaseModel):
    """Pydantic model for a story"""

    title: str = Field(..., description="The title of the story")
    rootNode: StoryNodeLLM = Field(..., description="The root node of the story")
