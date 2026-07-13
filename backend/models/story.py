"""we are going to have these db models definition of the type of data we want to store in our db, inside of fastapi it is called models so thats why it is inside a folder called models"""

# sqlachemy is an ORM (Object Relational Mapper) that allows us to interact with our database using python objects instead of writing raw SQL queries.
# It provides a high-level abstraction over the database, making it easier to work with data in a more Pythonic way.

from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from db.database import base


class Story(base):
    __tablename__ = "stories"

    # we need to have unique id for each story that what we are representing here
    # primary_key=True means each story will have a unique id and it will be the primary key of the table
    # index=True means we will create an index on this column to make it faster to query the database for stories by their id
    id = Column(Integer, primary_key=True, index=True)

    # index=True means you can also lookup stories by their title, so we will create an index on this column as well
    title = Column(String, index=True)

    session_id = Column(String, index=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # this is a one-to-many relationship, where one story can have many options to choose from and each option takes the story in a new direction
    # there are also one-to-one and many-to-many relationships, but we will not be using them in this project
    nodes = relationship("StoryNode", back_populates="story")


class StoryNode(base):
    __tablename__ = "story_nodes"

    id = Column(Integer, primary_key=True, index=True)
    story_id = Column(Integer, ForeignKey("stories.id"), index=True)
    content = Column(String)
    is_root = Column(Boolean, default=False)
    is_ending = Column(Boolean, default=False)
    is_winning_ending = Column(Boolean, default=False)
    options = Column(JSON, default=list)

    story = relationship("Story", back_populates="nodes")
