from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from db.database import create_tables
from db.migrations import run_startup_migrations
from routers import story, job

create_tables()  # create the tables in the database if they don't exist yet
run_startup_migrations()  # patch existing tables when simple columns are missing

app = FastAPI(
    title="Choose Your Own Adventure Game API",
    description="API to generate cool stories",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# cross origin resource sharing
# usually our frontend will run on a different port than our backend, so we need to allow it to access our backend
# our backend will run on port 8000, and our frontend will run on port 3000, so we need to allow requests from http://localhost:3000
# enables certain urls to interact with our backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# add the routers to the app, so that we can access the endpoints defined in them
app.include_router(story.router, prefix=settings.API_PREFIX)
app.include_router(job.router, prefix=settings.API_PREFIX)

# uvicorn is an ASGI server that will run our FastAPI app. It will listen on port 8000 and reload the app when we make changes to the code.
# out of the box, we cannot run our FastAPI api unless it has some webserver it is connected to.
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app="main:app", host="0.0.0.0", port=8000, reload=True)
