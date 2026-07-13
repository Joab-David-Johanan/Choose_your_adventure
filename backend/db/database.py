# create_engine is a function that creates a new SQLAlchemy engine instance.
# It takes a database URL as an argument and returns an engine object that can be used to connect to the database.
from sqlalchemy import create_engine

# sessionmaker is a function that creates a new SQLAlchemy session factory,
# that is used to create new session objects that can be used to interact with the database.
from sqlalchemy.orm import sessionmaker

# declarative_base is used for creating a base class for declarative class definitions.
# It is used to define the structure of the database tables and their relationships.
from sqlalchemy.ext.declarative import declarative_base

from core.config import settings

engine = create_engine(settings.DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

base = declarative_base()


def get_db():
    """
    yield ensure we do not have multiple connections to the database at the same time,
    and that we close the connection after we are done with it.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    base.metadata.create_all(bind=engine)
