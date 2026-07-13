# Project Setup Steps

<a id="table-of-contents"></a>

## Table of Contents

- [Step 1: Create Project Folder](#step-1-create-project-folder)
- [Step 2: Create Backend Folder](#step-2-create-backend-folder)
- [Step 3: Move Into Backend](#step-3-move-into-backend)
- [Step 4: Initialize Backend Project](#step-4-initialize-backend-project)
- [Step 5: Install Backend Dependencies](#step-5-install-backend-dependencies)
- [Step 6: Make Backend A Python Package](#step-6-make-backend-a-python-package)
- [Step 7: Create Environment File](#step-7-create-environment-file)
- [Step 8: Create Backend App Structure](#step-8-create-backend-app-structure)
- [Step 9: Add Starter Backend Files](#step-9-add-starter-backend-files)
- [Step 10: Set Up FastAPI Entry Point](#step-10-set-up-fastapi-entry-point)
- [Step 11: Load App Configuration Flow](#step-11-load-app-configuration)
- [Step 12: Set Up Database Connection](#step-12-set-up-database-connection)
- [Step 13: Define Story Database Models](#step-13-define-story-database-models)
- [Step 14: Define Story Job Database Model](#step-14-define-story-job-database-model)
- [Step 15: Define API Schemas](#step-15-define-api-schemas)
- [Step 16: Add API Routers](#step-16-add-api-routers)
- [Step 17: Configure Ruff Formatter](#step-17-configure-ruff-formatter)
- [Step 18: Write Story Prompt](#step-18-write-story-prompt)
- [Step 19: Define LLM Output Models](#step-19-define-llm-output-models)
- [Step 20: Build Story Generator](#step-20-build-story-generator)
- [Step 21: Use Story Generator In Story Router](#step-21-use-story-generator-in-story-router)
- [Step 22: Create React Frontend With Vite](#step-22-create-react-frontend-with-vite)
- [Step 23: Install Frontend Dependencies](#step-23-install-frontend-dependencies)
- [Step 24: Install Axios](#step-24-install-axios)
- [Step 25: Clean Vite Starter Files](#step-25-clean-vite-starter-files)
- [Step 26: Create Frontend Components Folder](#step-26-create-frontend-components-folder)
- [Step 27: Install React Router DOM](#step-27-install-react-router-dom)
- [Step 28: Build Loading Status Component](#step-28-build-loading-status-component)
- [Step 29: Replace App CSS Styling](#step-29-replace-app-css-styling)
- [Step 30: Update Global Index CSS](#step-30-update-global-index-css)
- [Step 31: Build Theme Input Component](#step-31-build-theme-input-component)
- [Step 32: Build Story Loader Component](#step-32-build-story-loader-component)
- [Step 33: Build Story Game Component](#step-33-build-story-game-component)
- [Step 34: Connect Story Game To Story Loader](#step-34-connect-story-game-to-story-loader)
- [Step 35: Set Up App Routing Shell](#step-35-set-up-app-routing-shell)
- [Step 36: Configure Vite API Proxy](#step-36-configure-vite-api-proxy)
- [Step 37: Build Story Generator Flow](#step-37-build-story-generator-flow)

---

<a id="step-1-create-project-folder"></a>

1. **Create Project Folder**

   Create a folder for your project and open it in VS Code.

   For this project, the folder is named `Choose_your_adventure`.

   ```bash
   mkdir Choose_your_adventure
   cd Choose_your_adventure
   code .
   ```

   `mkdir Choose_your_adventure` creates a new project folder.

   `cd Choose_your_adventure` moves your terminal into that folder.

   `code .` opens the current folder in VS Code.

   [Back to TOC](#table-of-contents)


---

<a id="step-2-create-backend-folder"></a>

2. **Create Backend Folder**

   Create a `backend` folder to store all backend code.

   ```bash
   mkdir backend
   ```

   This creates a dedicated folder for the backend application. Keeping backend code in its own folder makes the project easier to organize as it grows.

   [Back to TOC](#table-of-contents)

---

<a id="step-3-move-into-backend"></a>

3. **Move Into Backend**

   Move into the `backend` folder.

   ```bash
   cd backend
   ```

   This changes the terminal location to the backend folder, so the next commands affect the backend project instead of the whole repository.

   [Back to TOC](#table-of-contents)

---

<a id="step-4-initialize-backend-project"></a>

4. **Initialize Backend Project**

   Initialize the backend project with `uv`.

   ```bash
   uv init .
   ```

   `uv init .` creates a new Python project in the current folder. The `.` means "use this folder" instead of creating a new folder somewhere else.

   This usually creates files such as `pyproject.toml`, which stores project metadata and dependency information.

   [Back to TOC](#table-of-contents)

---

<a id="step-5-install-backend-dependencies"></a>

5. **Install Backend Dependencies**

   Install the backend dependencies.

   ```bash
   uv add "fastapi[all]" langchain langchain-openai python-dotenv sqlalchemy uvicorn psycopg2-binary
   ```

   `uv add` installs packages into the current Python project and records them in the project dependency file.

   `"fastapi[all]"` installs FastAPI with its optional extras, including common tools for validation, forms, settings, and server support.

   `langchain` provides framework tools for building applications that work with language models.

   `langchain-openai` connects LangChain to OpenAI models.

   `python-dotenv` loads environment variables from a `.env` file, which is useful for secrets such as API keys and database URLs.

   `sqlalchemy` is a Python toolkit and ORM for working with databases.

   `uvicorn` is an ASGI server that runs FastAPI applications.

   `psycopg2-binary` is a PostgreSQL database driver for Python.

   When this command ran, `uv` used Python `3.12.11`, created a virtual environment at `.venv`, resolved the dependency graph, and installed the required packages.

   [Back to TOC](#table-of-contents)

---

<a id="step-6-make-backend-a-python-package"></a>

6. **Make Backend A Python Package**

   Create an `__init__.py` file in the backend root.

   ```bash
   touch __init__.py
   ```

   On Windows PowerShell, the equivalent command is:

   ```powershell
   New-Item __init__.py
   ```

   `__init__.py` marks a folder as a Python package. A package is a folder that Python can treat as an importable module namespace.

   This helps with imports because Python can recognize the `backend` folder as part of the application's module structure. That makes it easier to import code across files as the project grows.

   For example, if the backend later contains files like `main.py`, `database.py`, and `routers/story.py`, package-style imports can look like this:

   ```python
   from backend.database import get_db
   from backend.routers.story import router
   ```

   Without a clear package structure, imports can become fragile because they may depend too much on the current working directory or how the application is started.

   [Back to TOC](#table-of-contents)

---

<a id="step-7-create-environment-file"></a>

7. **Create Environment File**

   Create a `.env` file in the backend root.

   ```bash
   touch .env
   ```

   On Windows PowerShell, the equivalent command is:

   ```powershell
   New-Item .env
   ```

   A `.env` file stores environment-specific configuration values, such as API keys, database URLs, model names, and other settings that should not be hard-coded into the application.

   This is necessary because private values should stay separate from source code. If an API key is written directly inside a Python file, it can accidentally be committed to version control or shared with other people.

   Example `.env` values might look like this:

   ```bash
   OPENAI_API_KEY=your_api_key_here
   DATABASE_URL=postgresql://user:password@localhost:5432/database_name
   ```

   The application can later load these values with `python-dotenv` and read them through environment variables.

   The `.env` file should usually be added to `.gitignore` so private keys are not committed to Git.

   [Back to TOC](#table-of-contents)

---

<a id="step-8-create-backend-app-structure"></a>

8. **Create Backend App Structure**

   Create folders for organizing the backend application.

   ```bash
   mkdir core db models routers schemas
   ```

   These folders separate the backend into clear responsibilities. This makes the project easier to understand, test, and expand.

   `core` is typically used for central application configuration and shared setup code. Examples include settings, environment loading, security helpers, constants, and application-wide utilities.

   `db` is typically used for database setup and database connection code. Examples include the SQLAlchemy engine, database session creation, and helper functions for connecting to PostgreSQL.

   `models` is typically used for database models. These classes describe how application data is stored in database tables.

   `routers` is typically used for FastAPI route files. Routes define the API endpoints, such as `GET /stories`, `POST /choices`, or `GET /health`.

   `schemas` is typically used for request and response shapes. In FastAPI, these are usually Pydantic models that validate incoming data and control the structure of outgoing API responses.

   A common FastAPI architecture is:

   ```text
   backend/
     core/
     db/
     models/
     routers/
     schemas/
     main.py
   ```

   In this structure, `main.py` starts the FastAPI app, `routers` define the API surface, `schemas` define the data contracts, `models` define database tables, `db` handles database connectivity, and `core` holds shared configuration.

   [Back to TOC](#table-of-contents)

---

<a id="step-9-add-starter-backend-files"></a>

9. **Add Starter Backend Files**

   Add starter files inside the backend folders.

   ```text
   backend/
     core/
       __init__.py
       config.py
       models.py
       prompts.py
       story_generator.py
     db/
       __init__.py
       database.py
     models/
       __init__.py
       job.py
       story.py
     routers/
       __init__.py
       job.py
       story.py
     schemas/
       __init__.py
       job.py
       story.py
   ```

   `core/__init__.py` marks the `core` folder as a Python package.

   `core/config.py` can hold application settings, environment variable loading, and shared configuration.

   `core/models.py` can hold shared AI or application model setup if the project needs central model-related logic.

   `core/prompts.py` can hold prompt templates used for generating story content.

   `core/story_generator.py` can hold the logic that creates or continues adventure story text.

   `db/__init__.py` marks the `db` folder as a Python package.

   `db/database.py` can hold the database engine, session setup, and connection helpers.

   `models/__init__.py` marks the `models` folder as a Python package.

   `models/job.py` can define the database table/model for background jobs or generated story tasks.

   `models/story.py` can define the database table/model for story data.

   `routers/__init__.py` marks the `routers` folder as a Python package.

   `routers/job.py` can define API endpoints related to jobs, such as checking job status.

   `routers/story.py` can define API endpoints related to stories, such as creating or continuing a story.

   `schemas/__init__.py` marks the `schemas` folder as a Python package and can export commonly used schemas.

   `schemas/job.py` can define request and response schemas for job-related API data.

   `schemas/story.py` can define request and response schemas for story-related API data.

   [Back to TOC](#table-of-contents)

---

<a id="step-10-set-up-fastapi-entry-point"></a>

10. **Set Up FastAPI Entry Point**

   Add the initial FastAPI setup in `main.py`.

   `main.py` creates the main FastAPI application object:

   ```python
   app = FastAPI(...)
   ```

   This object is the entry point for the backend API. It stores the app title, description, version, and documentation URLs.

   The `docs_url="/docs"` setting enables Swagger UI documentation at `/docs`.

   The `redoc_url="/redoc"` setting enables ReDoc documentation at `/redoc`.

   The CORS middleware allows the backend to accept requests from a frontend that may run on a different origin, such as a different port during local development.

   ```python
   app.add_middleware(CORSMiddleware, ...)
   ```

   The `uvicorn.run(...)` block starts the FastAPI app with Uvicorn when `main.py` is run directly.

   ```python
   if __name__ == "__main__":
       uvicorn.run(app="main:app", host="0.0.0.0", port=8000, reload=True)
   ```

   `host="0.0.0.0"` makes the app listen on all available network interfaces.

   `port=8000` runs the backend on port `8000`.

   `reload=True` restarts the server automatically when code changes during development.

   [Back to TOC](#table-of-contents)

---

<a id="step-11-load-app-configuration"></a>

11. **Load App Configuration Flow**

   Load environment settings through `core/config.py` and use them in `main.py`.

   The `.env` file now stores configuration values such as:

   ```bash
   DATABASE_URL=sqlite:///./database.db
   API_PREFIX=/api
   DEBUG=True
   ALLOWED_ORIGINS=https://localhost:3000,https://localhost:5173
   OPENAI_API_KEY=
   ```

   `core/config.py` defines a `Settings` class using `BaseSettings` from `pydantic-settings`.

   ```python
   class Settings(BaseSettings):
       API_PREFIX: str = "/api"
       DEBUG: bool = False
       DATABASE_URL: str
       ALLOWED_ORIGINS: str = ""
       OPENAI_API_KEY: str
   ```

   This gives the application one central place to define required configuration values and their expected types.

   When `settings = Settings()` runs, Pydantic reads values from `.env`, validates them, applies defaults where available, and makes them available through the `settings` object.

   The `ALLOWED_ORIGINS` validator converts a comma-separated string from `.env` into a Python list:

   ```python
   https://localhost:3000,https://localhost:5173
   ```

   becomes:

   ```python
   ["https://localhost:3000", "https://localhost:5173"]
   ```

   This is useful because `.env` files store plain text, but FastAPI's CORS middleware expects `allow_origins` to receive a list.

   `main.py` imports the settings object:

   ```python
   from core.config import settings
   ```

   Then it uses `settings.ALLOWED_ORIGINS` inside the CORS middleware:

   ```python
   allow_origins=settings.ALLOWED_ORIGINS
   ```

   This is better than hard-coding allowed origins directly in `main.py` because configuration can change between local development, testing, and production without rewriting application code.

   Important: variable names in `.env` must exactly match the field names defined in `Settings`. If the names do not match, the application may not load the expected value, or validation may fail during startup.

   Flow:

   ```text
   .env values -> Settings class validates them -> settings object is created -> main.py imports settings -> app uses settings for runtime behavior
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-12-set-up-database-connection"></a>

12. **Set Up Database Connection**

   Add the database setup code in `db/database.py`.

   This file creates the shared database layer for the backend. It reads `settings.DATABASE_URL` from the app configuration and passes it into SQLAlchemy's `create_engine`.

   ```python
   engine = create_engine(settings.DATABASE_URL)
   ```

   The `engine` represents the connection point between the Python application and the database.

   `sessionmaker` creates a reusable session factory:

   ```python
   sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
   ```

   A session is the object the app uses to talk to the database during a request, such as reading, creating, updating, or deleting records.

   `base = declarative_base()` creates the base class that all SQLAlchemy database models inherit from.

   `get_db()` creates a database session, gives it to the route or service that needs it, and closes it afterward. This prevents database connections from staying open longer than necessary.

   `create_tables()` uses the registered SQLAlchemy models to create database tables.

   Flow:

   ```text
   .env -> core/config.py -> settings.DATABASE_URL -> db/database.py -> SQLAlchemy engine/session/base
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-13-define-story-database-models"></a>

13. **Define Story Database Models**

   Add the story-related database models in `models/story.py`.

   This file defines the database structure for storing stories and their story nodes.

   `Story` represents the main story record. It stores information like the story `id`, `title`, `session_id`, and creation time.

   ```python
   class Story(base):
       __tablename__ = "stories"
   ```

   `StoryNode` represents a specific point or scene inside a story. It stores the node content, whether it is the starting node, whether it is an ending, and the options the user can choose from.

   ```python
   class StoryNode(base):
       __tablename__ = "story_nodes"
   ```

   The relationship between `Story` and `StoryNode` lets one story have many nodes:

   ```python
   nodes = relationship("StoryNode", back_populates="story")
   ```

   This matters because a choose-your-own-adventure story is not just one block of text. It is a connected set of scenes, choices, and possible endings.

   Flow:

   ```text
   db/database.py creates base -> models/story.py inherits from base -> SQLAlchemy maps classes to tables
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-14-define-story-job-database-model"></a>

14. **Define Story Job Database Model**

   Add the story generation job model in `models/job.py`.

   `StoryJob` represents the process of creating a story. This is useful because story generation can take time, so the app may need to track whether a story is pending, completed, or failed.

   ```python
   class StoryJob(base):
       __tablename__ = "story_jobs"
   ```

   The model stores fields such as `job_id`, `session_id`, `theme`, `status`, `story_id`, `error`, `created_at`, and `completed_job`.

   `job_id` gives the app a unique string identifier for tracking a generation request.

   `status` can describe the current state of the job, such as pending, processing, completed, or failed.

   `story_id` can stay empty at first because the story may not exist yet when the job is created. After generation finishes, the job can be updated with the created story's id.

   `error` can store failure information if story generation does not complete successfully.

   Flow:

   ```text
   user requests story -> app creates StoryJob -> generation runs -> Story is created -> StoryJob is updated
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-15-define-api-schemas"></a>

15. **Define API Schemas**

   Add request and response schemas in `schemas/story.py` and `schemas/job.py`.

   Schemas define the shape of data that the API accepts from clients and returns back to clients. In FastAPI, these are Pydantic models, so they also provide validation, serialization, and automatic documentation.

   `schemas/__init__.py` describes the purpose of the schema package: API input and output types live here.

   `StoryOptionsSchema` represents one option a user can choose from a story node. It stores the visible option text and, when available, the `node_id` that option leads to.

   `StoryNodeBase` holds the common fields shared by story node schemas: the node content and whether the node is an ending or winning ending.

   `CompleteStoryNodeResponse` extends `StoryNodeBase` for API responses. It adds the node `id` and the list of available options. This is what the frontend can use to show the current scene and possible choices.

   `StoryBase` holds fields shared by story request/response schemas, such as `title` and `session_id`.

   `CreateStoryRequest` extends `StoryBase` and adds `theme`. This is the request body a client can send when asking the API to create a new story.

   `CompleteStoryResponse` extends `StoryBase` and represents a full story response. It includes the story `id`, `created_at`, the `root_node`, and all story nodes.

   `StoryJobBase` holds the common job field `theme`, which describes what kind of story should be generated.

   `StoryJobCreate` extends `StoryJobBase` and represents the request body for starting a new story generation job.

   `StoryJobResponse` represents the response returned when checking or creating a story job. It includes the `job_id`, `status`, timestamps, optional `story_id`, and optional `error`.

   `from_attributes = True` allows Pydantic to build a schema from object attributes, which is useful when returning SQLAlchemy model objects from the database.

   Why this exists:

   ```text
   Database models define how data is stored.
   Schemas define how data enters and leaves the API.
   ```

   Flow:

   ```text
   client sends JSON -> FastAPI validates it with a request schema -> backend uses database models internally -> FastAPI serializes the result with a response schema -> client receives clean JSON
   ```

   Keep schema field types aligned with the data they represent. For example, if a field maps directly to a database column, the schema type should usually match the model column type.

   [Back to TOC](#table-of-contents)

---

<a id="step-16-add-api-routers"></a>

16. **Add API Routers**

   Add route handlers in `routers/story.py` and `routers/job.py`.

   Routers organize API endpoints into separate files instead of putting every route directly inside `main.py`.

   In `main.py`, the routers are connected to the FastAPI app:

   ```python
   app.include_router(story.router, prefix=settings.API_PREFIX)
   app.include_router(job.router, prefix=settings.API_PREFIX)
   ```

   Because `settings.API_PREFIX` is `/api`, the story router becomes available under:

   ```text
   /api/stories
   ```

   and the job router becomes available under:

   ```text
   /api/jobs
   ```

   `routers/story.py` defines story-related endpoints. The `POST /stories/create` endpoint creates a `StoryJob`, saves it with `pending` status, schedules `generate_story_task()` as a background task, and returns the job response.

   `get_session_id()` reads a `session_id` cookie if it exists. If not, it creates a new UUID so the app can associate requests with a browser session.

   `generate_story_task()` runs after the response is returned. It creates its own database session, finds the job, updates the status to `in_progress`, then eventually marks it as `completed` or `failed`.

   `GET /stories/{story_id}/complete` is intended to return a complete story tree, but the tree-building logic is still a placeholder.

   `routers/job.py` defines job-related endpoints. The `GET /jobs/{job_id}` endpoint looks up a story generation job and returns its current status.

   Flow:

   ```text
   main.py includes routers
   -> client calls POST /api/stories/create
   -> FastAPI validates request with CreateStoryRequest
   -> get_db provides a database session
   -> get_session_id reads or creates the session cookie
   -> StoryJob is saved with pending status
   -> background task is scheduled
   -> API returns StoryJobResponse
   -> client checks GET /api/jobs/{job_id}
   -> job status shows pending, in_progress, completed, or failed
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-17-configure-ruff-formatter"></a>

17. **Configure Ruff Formatter**

   Add Ruff as the project formatter for the backend.

   From the `backend` folder, install Ruff as a development dependency:

   ```bash
   uv add --dev ruff
   ```

   This adds Ruff to the backend project so formatting can be run consistently from the command line and from VS Code.

   Add the project-level formatter settings to `backend/pyproject.toml`:

   ```toml
   [tool.ruff]
   line-length = 100

   [tool.ruff.format]
   quote-style = "double"
   indent-style = "space"
   line-ending = "auto"
   ```

   `line-length = 100` tells Ruff when to wrap long lines. A wider line length can make function signatures and chained calls easier to read.

   `quote-style = "double"` keeps strings consistently formatted with double quotes.

   `indent-style = "space"` keeps indentation consistent with standard Python style.

   `line-ending = "auto"` lets Ruff preserve the correct line ending style for the environment.

   Run the formatter manually:

   ```bash
   uv run ruff format .
   ```

   Configure VS Code to use Ruff for Python formatting:

   ```json
   {
     "[python]": {
       "editor.defaultFormatter": "charliermarsh.ruff",
       "editor.formatOnSave": true
     }
   }
   ```

   Flow:

   ```text
   install Ruff
   -> configure backend/pyproject.toml
   -> VS Code reads the project formatter settings
   -> format on save applies the same style everywhere
   -> uv run ruff format . can format the whole backend manually
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-18-write-story-prompt"></a>

18. **Write Story Prompt**

   Add the story-generation prompt in `core/prompts.py`.

   `STORY_PROMPT` gives the LLM its role, story requirements, branching rules, and output rules. This is where the backend tells the model what kind of story to create and what structure the response must follow.

   The important part is this placeholder:

   ```python
   {format_instructions}
   ```

   That placeholder is filled later by the `PydanticOutputParser`. It tells the LLM the exact JSON shape needed for the output to match the Pydantic models.

   `json_structure` is an example of the expected story shape. It shows that a story should have a `title`, a `rootNode`, nested `options`, and `nextNode` values.

   Flow:

   ```text
   prompt defines story rules
   -> parser injects format instructions
   -> LLM receives clear output expectations
   -> response is easier to parse into structured data
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-19-define-llm-output-models"></a>

19. **Define LLM Output Models**

   Add the LLM response models in `core/models.py`.

   These are Pydantic models for the data the LLM should return. They are not database models. Their job is to describe the structured JSON shape expected from the model before that data is saved to the database.

   `StoryOptionLLM` represents one choice in the story. It contains the option `text` shown to the user and a `nextNode` that describes where that choice leads.

   `StoryNodeLLM` represents one scene in the story. It stores the scene `content`, whether the node is an ending, whether it is a winning ending, and the available options.

   `StoryLLM` represents the full generated story. It contains the story `title` and the `rootNode`, which is the first scene of the adventure.

   Why this exists:

   ```text
   LLM output starts as text
   -> Pydantic models define the expected structure
   -> parser validates the text against that structure
   -> backend can safely use fields like title, rootNode, content, and options
   ```

   Flow:

   ```text
   StoryLLM
   -> rootNode: StoryNodeLLM
   -> options: list[StoryOptionLLM]
   -> each option has nextNode
   -> nextNode becomes another StoryNodeLLM
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-20-build-story-generator"></a>

20. **Build Story Generator**

   Add the story-generation service in `core/story_generator.py`.

   `StoryGenerator` is the backend class that connects the prompt, the LLM, the parser, and the database.

   `_get_llm()` creates the `ChatOpenAI` client using values from `settings`, such as the model name, API key, temperature, and max token limit.

   ```python
   llm = cls._get_llm()
   ```

   `generate_story()` creates a `PydanticOutputParser` for `StoryLLM`. This parser provides format instructions for the prompt and later parses the model response into a structured Pydantic object.

   ```python
   story_parser = PydanticOutputParser(pydantic_object=StoryLLM)
   ```

   The prompt is built with a system message and a user message. The system message uses `STORY_PROMPT`, and the user message passes the selected theme.

   ```python
   prompt = ChatPromptTemplate.from_messages(
       [
           ("system", STORY_PROMPT),
           ("user", f"Generate a story with the theme: {theme}"),
       ]
   ).partial(format_instructions=story_parser.get_format_instructions())
   ```

   After the LLM responds, the text is parsed:

   ```python
   story_structure = story_parser.parse(response_text)
   ```

   Then the generator creates a `Story` database row for the title and session. After that, it recursively creates `StoryNode` rows for the root node and all nested child nodes.

   `_process_story_node()` converts each structured LLM node into a database `StoryNode`. If a node has options, it recursively processes each option's `nextNode`, creates the child node, and stores the option text with the child node ID.

   Flow:

   ```text
   theme
   -> build prompt with STORY_PROMPT
   -> inject parser format instructions
   -> call OpenAI model
   -> parse response into StoryLLM
   -> create Story row
   -> recursively create StoryNode rows
   -> store option text and child node IDs
   -> commit database transaction
   -> return Story
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-21-use-story-generator-in-story-router"></a>

21. **Use Story Generator In Story Router**

   Use `StoryGenerator.generate_story()` inside `routers/story.py`.

   The router should not contain all the LLM generation logic directly. Its job is to handle the API request, create the job record, start the background task, and return a response to the client.

   In `create_story()`, the API creates a `StoryJob` with `pending` status and schedules `generate_story_task()`.

   ```python
   background_tasks.add_task(
       generate_story_task,
       job_id=job_id,
       session_id=session_id,
       theme=request.theme,
   )
   ```

   In `generate_story_task()`, the background task creates its own database session, marks the job as `in_progress`, calls the story generator, then updates the job with either `completed` or `failed`.

   ```python
   story = StoryGenerator.generate_story(db, session_id=session_id, theme=theme)
   job.story_id = story.id
   job.status = "completed"
   ```

   This keeps the API responsive. The client gets a `job_id` immediately instead of waiting for the LLM to finish generating the full story.

   Full flow:

   ```text
   client sends POST /api/stories/create with theme
   -> FastAPI validates CreateStoryRequest
   -> router creates StoryJob with pending status
   -> router schedules generate_story_task
   -> API returns StoryJobResponse immediately
   -> background task marks job in_progress
   -> StoryGenerator calls LLM and parses response
   -> Story and StoryNode rows are saved
   -> job gets story_id and completed status
   -> client checks GET /api/jobs/{job_id}
   -> client can use story_id to fetch the complete story
   ```

   Architecture reasoning:

   ```text
   routers handle HTTP
   core/story_generator.py handles story generation logic
   core/prompts.py handles prompt instructions
   core/models.py handles LLM output structure
   models/ handles database storage
   schemas/ handles API input and output
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-22-create-react-frontend-with-vite"></a>

22. **Create React Frontend With Vite**

   From the project root, create the frontend React app using Vite.

   ```bash
   npm create vite@latest -- --template react
   ```

   `npm create vite@latest` runs Vite's project scaffolding tool.

   `--template react` tells Vite to create a React project instead of a vanilla JavaScript project.

   The `--` separates npm's command options from the options that should be passed to Vite.

   If the command is run from inside an existing `frontend` folder, Vite scaffolds the React app in that current folder. If it is run from the project root, Vite may ask for a project name, such as `frontend`.

   Flow:

   ```text
   project root
   -> create frontend app with Vite
   -> Vite generates React starter files
   -> frontend folder becomes the React application
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-23-install-frontend-dependencies"></a>

23. **Install Frontend Dependencies**

   Move into the frontend folder.

   ```bash
   cd frontend
   ```

   Then install the dependencies listed in the frontend `package.json`.

   ```bash
   npm install
   ```

   `npm install` reads `package.json`, downloads the required packages, and creates the `node_modules` folder and `package-lock.json`.

   This step is necessary because Vite creates the project files, but the actual installed JavaScript packages must still be downloaded before the frontend can run.

   Flow:

   ```text
   cd frontend
   -> npm install
   -> dependencies are installed
   -> frontend project is ready to run locally
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-24-install-axios"></a>

24. **Install Axios**

   Install Axios inside the frontend project.

   ```bash
   npm install axios
   ```

   `axios` is a JavaScript library used to make HTTP requests from the frontend to the backend API.

   In this project, Axios can be used by the React frontend to call routes such as:

   ```text
   POST /api/stories/create
   GET /api/jobs/{job_id}
   GET /api/stories/{story_id}/complete
   ```

   Flow:

   ```text
   React UI action
   -> Axios sends HTTP request
   -> FastAPI backend handles the route
   -> backend returns JSON
   -> React updates the UI with the response
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-25-clean-vite-starter-files"></a>

25. **Clean Vite Starter Files**

   Remove the default starter assets and extra demo code generated by Vite.

   The `src/assets` folder was removed because the default Vite images are only starter/demo files. They are not part of the actual choose-your-own-adventure app.

   `App.jsx` was also cleaned so it no longer renders the default Vite UI. Right now, it is an empty app shell:

   ```jsx
   import "./App.css"

   function App() {
     return (
       <>
       </>
     )
   }

   export default App
   ```

   This gives the frontend a clean starting point before adding real routes, pages, and components.

   Flow:

   ```text
   remove starter assets
   -> remove demo JSX from App.jsx
   -> keep App as the main React shell
   -> prepare the app for real project components
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-26-create-frontend-components-folder"></a>

26. **Create Frontend Components Folder**

   Create a `components` folder inside `frontend/src`.

   This folder will store reusable React components for the story UI.

   Current planned component files:

   ```text
   frontend/src/components/ThemeInput.jsx
   frontend/src/components/StoryLoader.jsx
   frontend/src/components/StoryGenerator.jsx
   frontend/src/components/StoryGame.jsx
   frontend/src/components/LoadingStatus.jsx
   ```

   Since these files do not have code yet, they are placeholders for the frontend structure. Based on their names:

   `ThemeInput.jsx` can handle the user's story theme input.

   `StoryGenerator.jsx` can coordinate starting story generation from the UI.

   `LoadingStatus.jsx` can show pending, in-progress, completed, or failed job states.

   `StoryLoader.jsx` can load generated story data from the backend.

   `StoryGame.jsx` can display the actual choose-your-own-adventure gameplay.

   Flow:

   ```text
   App.jsx
   -> components folder
   -> smaller UI pieces
   -> each component owns one part of the frontend experience
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-27-install-react-router-dom"></a>

27. **Install React Router DOM**

   Install React Router DOM inside the frontend project.

   ```bash
   npm install react-router-dom
   ```

   `react-router-dom` is the standard routing library for React web apps. It lets the frontend show different screens based on the browser URL without reloading the whole page.

   In this project, it can be used to separate screens such as:

   ```text
   /              -> story theme/start screen
   /loading/:id   -> job loading/status screen
   /story/:id     -> playable story screen
   ```

   Flow:

   ```text
   user visits a frontend URL
   -> React Router matches the path
   -> correct component/page is rendered
   -> React stays in control without a full page refresh
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-28-build-loading-status-component"></a>

28. **Build Loading Status Component**

   Add code to `frontend/src/components/LoadingStatus.jsx`.

   `LoadingStatus` is a small presentational React component that shows the user that a story is being generated.

   It receives `theme` as a prop:

   ```jsx
   function LoadingStatus({ theme }) {
   ```

   That lets the component display a message such as:

   ```text
   Generating Your fantasy Story
   ```

   The component renders:

   ```text
   loading-container
   -> heading with the selected theme
   -> loading-animation
   -> spinner
   -> loading-info text
   ```

   This component does not call the backend by itself. Its job is only to display loading UI while another part of the app checks the job status.

   Flow:

   ```text
   user starts story generation
   -> frontend stores selected theme
   -> LoadingStatus receives theme as a prop
   -> user sees loading message and spinner
   -> app waits for backend job to finish
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-29-replace-app-css-styling"></a>

29. **Replace App CSS Styling**

   Replace the default Vite `App.css` with project-specific styles.

   The new CSS defines shared design values at the top with CSS variables:

   ```css
   :root {
     --primary-color: #4a6fa5;
     --secondary-color: #166d89;
     --accent-color: #48cae4;
     --text-color: #333;
     --background-color: #f8f9fa;
     --card-background: #ffffff;
     --success-color: #4caf50;
     --error-color: #f44336;
     --border-radius: 8px;
     --box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
   }
   ```

   These variables make the styling consistent because buttons, cards, loading states, errors, and story UI can reuse the same colors, radius, and shadow.

   The CSS also adds styles for:

   ```text
   app layout
   header and footer
   buttons
   theme input form
   loading spinner
   story container
   story actions
   story loader
   story game
   ending messages
   error messages
   ```

   The spinner is created with CSS animation:

   ```css
   @keyframes spin {
     to { transform: rotate(360deg); }
   }
   ```

   This means the loading animation does not need JavaScript. CSS handles the rotation visually.

   Flow:

   ```text
   React components use className values
   -> App.css defines those class styles
   -> CSS variables keep the design consistent
   -> loading, story, buttons, and errors share the same visual system
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-30-update-global-index-css"></a>

30. **Update Global Index CSS**

   Update `frontend/src/index.css`.

   `index.css` is the global stylesheet for the React app. It applies base styles that affect the whole page, while `App.css` focuses more on app-specific components and layouts.

   The updated `:root` section sets the default font, text rendering behavior, text color, and page background:

   ```css
   :root {
     font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
     line-height: 1.5;
     font-weight: 400;
     color: #333;
     background-color: #f8f9fa;
   }
   ```

   The universal selector resets layout spacing and makes sizing easier to reason about:

   ```css
   * {
     box-sizing: border-box;
     margin: 0;
     padding: 0;
   }
   ```

   `body` sets the page minimum size so the app has a stable full-screen foundation:

   ```css
   body {
     margin: 0;
     min-width: 320px;
     min-height: 100vh;
   }
   ```

   The heading styles define consistent default sizes for `h1`, `h2`, and `h3`.

   The dark-mode media query adjusts the root colors and button colors when the user's system prefers dark mode:

   ```css
   @media (prefers-color-scheme: dark) {
     :root {
       color: #f8f9fa;
       background-color: #1a1a2e;
     }
   }
   ```

   Flow:

   ```text
   main.jsx imports index.css
   -> index.css applies global page defaults
   -> App.css applies app/component-specific styles
   -> components render with consistent baseline styling
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-31-build-theme-input-component"></a>

31. **Build Theme Input Component**

   Add code to `frontend/src/components/ThemeInput.jsx`.

   `ThemeInput` is the component that lets the user enter the story theme before generation starts.

   It imports `useState` because the component needs to remember two pieces of local UI state:

   ```jsx
   const [theme, setTheme] = useState("")
   const [error, setError] = useState("")
   ```

   `theme` stores what the user types into the input.

   `error` stores a validation message when the user submits an empty theme.

   The component receives `onSubmit` as a prop:

   ```jsx
   function ThemeInput({ onSubmit }) {
   ```

   This lets the parent component decide what should happen after a valid theme is submitted. `ThemeInput` owns the form UI, but it does not own the full story-generation process.

   `handleSubmit()` prevents the browser's default form refresh:

   ```jsx
   e.preventDefault()
   ```

   Then it checks whether the theme is empty:

   ```jsx
   if (!theme.trim()) {
     setError("Please enter a theme name")
     return
   }
   ```

   If the theme is valid, it passes the theme upward:

   ```jsx
   onSubmit(theme)
   ```

   The input is controlled by React because its value comes from state:

   ```jsx
   value={theme}
   onChange={(e) => setTheme(e.target.value)}
   ```

   Flow:

   ```text
   user types a theme
   -> theme state updates
   -> user submits form
   -> handleSubmit prevents page refresh
   -> empty theme shows error
   -> valid theme calls onSubmit(theme)
   -> parent component can start story generation
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-32-build-story-loader-component"></a>

32. **Build Story Loader Component**

   Add code to `frontend/src/components/StoryLoader.jsx`.

   `StoryLoader` is responsible for loading a completed story from the backend based on the story ID in the URL.

   It uses React Router to read the route parameter and navigate back to the home page when needed:

   ```jsx
   const { id } = useParams()
   const navigate = useNavigate()
   ```

   It stores three pieces of UI state:

   ```jsx
   const [story, setStory] = useState(null)
   const [loading, setLoading] = useState(true)
   const [error, setError] = useState(null)
   ```

   `story` stores the loaded story response.

   `loading` controls whether the loading UI should be shown.

   `error` stores a user-friendly message if the story cannot be loaded.

   `loadStory()` calls the backend API:

   ```jsx
   const response = await axios.get(`${API_BASE_URL}/stories/${storyId}/complete`)
   ```

   The endpoint being called is:

   ```text
   GET /api/stories/{story_id}/complete
   ```

   The `useEffect()` runs whenever the URL `id` changes:

   ```jsx
   useEffect(() => {
     loadStory(id)
   }, [id, loadStory])
   ```

   The hook warning was fixed by wrapping `loadStory` in `useCallback`. This gives React a stable function reference that can safely be included in the dependency array:

   ```jsx
   const loadStory = useCallback(async (storyId) => {
     ...
   }, [])
   ```

   Because this route loader intentionally fetches data when the URL changes, the stricter React hooks lint rule was disabled only for that specific effect call:

   ```jsx
   // eslint-disable-next-line react-hooks/set-state-in-effect
   loadStory(id)
   ```

   This is a targeted exception, not a global ESLint change.

   Flow:

   ```text
   user visits /story/:id
   -> StoryLoader reads id from the URL
   -> useEffect runs because id is available
   -> loadStory calls GET /api/stories/{id}/complete
   -> loading state shows LoadingStatus while waiting
   -> success stores the story response
   -> 404 shows a Story Not Found message
   -> button navigates user back to /
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-33-build-story-game-component"></a>

33. **Build Story Game Component**

   Add code to `frontend/src/components/StoryGame.jsx`.

   `StoryGame` is the component that displays the playable choose-your-own-adventure story. It receives the full `story` object and an optional `onNewStory` callback from its parent.

   The component keeps track of the current story node:

   ```jsx
   const [currentNodeId, setCurrentNodeId] = useState(rootNodeId)
   ```

   `rootNodeId` comes from the story response:

   ```jsx
   const rootNodeId = story?.root_node?.id ?? null
   ```

   When a new story is loaded, the component resets back to the root node:

   ```jsx
   useEffect(() => {
     setCurrentNodeId(rootNodeId)
   }, [rootNodeId])
   ```

   The current node is found from `story.all_nodes`:

   ```jsx
   const currentNode = story.all_nodes?.[currentNodeId]
   ```

   Then the component derives whether the node is an ending and what options are available:

   ```jsx
   const isEnding = currentNode.is_ending
   const isWinningEnding = currentNode.is_winning_ending
   const options = !isEnding && currentNode.options ? currentNode.options : []
   ```

   Choosing an option moves the user to the next node:

   ```jsx
   const chooseOption = (optionId) => {
     setCurrentNodeId(optionId)
   }
   ```

   Restarting the story moves the user back to the root node:

   ```jsx
   const restartStory = () => {
     setCurrentNodeId(rootNodeId)
   }
   ```

   Errors fixed in this step:

   ```text
   storyGame was renamed to StoryGame because React components should be PascalCase
   setisEnding was removed because the correct state setter would have been setIsEnding
   duplicate node/option/ending state was removed and derived from currentNode instead
   "isWinningEnding" was changed from a string check to the actual isWinningEnding boolean
   the missing closing brace/parenthesis around the onNewStory button was fixed
   the extra closing div was removed
   the final JSX return was rewritten with balanced opening and closing tags
   ```

   Flow:

   ```text
   StoryLoader passes loaded story into StoryGame
   -> StoryGame starts at root_node
   -> currentNode is read from all_nodes[currentNodeId]
   -> if currentNode is not ending, options are shown
   -> user clicks an option
   -> currentNodeId changes to option.node_id
   -> new node content is displayed
   -> ending nodes show winning or ending message
   -> restart returns to the root node
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-34-connect-story-game-to-story-loader"></a>

34. **Connect Story Game To Story Loader**

   Update `frontend/src/components/StoryLoader.jsx` so it imports and renders `StoryGame`.

   The new import connects the loader component to the game display component:

   ```jsx
   import StoryGame from "./StoryGame"
   ```

   Once the story has loaded successfully, `StoryLoader` now renders `StoryGame`:

   ```jsx
   <StoryGame story={story} onNewStory={createNewStory} />
   ```

   `story={story}` passes the loaded backend response into `StoryGame`.

   `onNewStory={createNewStory}` passes a callback that lets `StoryGame` send the user back to the start screen when they want to create another story.

   The TODO line was also changed from a plain `//` comment to a JSX comment:

   ```jsx
   {/* TODO: write the story display component here */}
   ```

   This matters because plain `//` text inside JSX can be treated like visible page content. JSX comments must use `{/* ... */}`.

   Flow:

   ```text
   StoryLoader loads story from backend
   -> story state is populated
   -> StoryLoader renders StoryGame
   -> StoryGame receives the story object
   -> user can play through the story nodes
   -> onNewStory can navigate back to /
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-35-set-up-app-routing-shell"></a>

35. **Set Up App Routing Shell**

   Update `frontend/src/App.jsx`.

   `App.jsx` is now the top-level React component that sets up the main app layout and frontend routing.

   It imports the project styles:

   ```jsx
   import "./App.css"
   ```

   It imports routing tools from React Router:

   ```jsx
   import { BrowserRouter as Router, Routes, Route } from "react-router-dom"
   ```

   `BrowserRouter` is renamed to `Router` for shorter usage in JSX. It enables browser-based routing, so React can render different components based on the URL.

   It also imports the story-loading page/component:

   ```jsx
   import StoryLoader from "./components/StoryLoader"
   ```

   The whole app is wrapped in `Router`:

   ```jsx
   <Router>
     ...
   </Router>
   ```

   This makes route information available to child components such as `StoryLoader`, which uses `useParams()` and `useNavigate()`.

   The main route is defined here:

   ```jsx
   <Route path="/story/:id" element={<StoryLoader />} />
   ```

   `:id` is a dynamic route parameter. If the user visits `/story/7`, React Router passes `7` as the `id` parameter to `StoryLoader`.

   The app layout now has:

   ```text
   Router
   -> app-container
   -> header
   -> main
   -> Routes
   -> Route /story/:id
   -> StoryLoader
   ```

   Flow:

   ```text
   user visits /story/:id
   -> BrowserRouter reads the URL
   -> Routes finds the matching Route
   -> /story/:id renders StoryLoader
   -> StoryLoader reads id with useParams
   -> StoryLoader loads story from backend
   -> StoryGame displays the playable story
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-36-configure-vite-api-proxy"></a>

36. **Configure Vite API Proxy**

   Update `frontend/vite.config.js` to proxy API requests to the FastAPI backend during local development.

   The config now includes:

   ```js
   export default defineConfig({
     plugins: [react()],
     server: {
       proxy: {
         "/api": {
           target: "http://localhost:8000",
           changeOrigin: true,
           secure: false,
         },
       },
     },
   })
   ```

   The frontend runs on Vite's dev server, usually:

   ```text
   http://localhost:5173
   ```

   The backend runs on FastAPI/Uvicorn:

   ```text
   http://localhost:8000
   ```

   Without a proxy, browser requests from the frontend to the backend can run into cross-origin issues because they are on different ports.

   The proxy means a frontend request like this:

   ```js
   axios.get("/api/stories/1/complete")
   ```

   is sent by Vite to:

   ```text
   http://localhost:8000/api/stories/1/complete
   ```

   `"/api"` tells Vite which requests should be forwarded.

   `target` tells Vite where to send those requests.

   `changeOrigin: true` changes the request origin header so the backend sees the request as coming from the proxy target.

   `secure: false` allows proxying without requiring HTTPS certificates in local development.

   Flow:

   ```text
   React calls /api/stories/{id}/complete
   -> Vite dev server receives the /api request
   -> Vite proxy forwards it to http://localhost:8000
   -> FastAPI handles the request
   -> FastAPI returns JSON
   -> Vite passes the response back to React
   ```

   [Back to TOC](#table-of-contents)

---

<a id="step-37-build-story-generator-flow"></a>

37. **Build Story Generator Flow**

   First, add code to `frontend/src/components/StoryGenerator.jsx`.

   After `StoryGenerator.jsx` is ready, update `frontend/src/App.jsx` with the home route.

   This order matters for learning because the component was built first, then it was connected into the app through routing.

   `StoryGenerator` is the frontend component that starts story generation, tracks the backend job, polls for status, and navigates to the finished story.

   File modification order:

   ```text
   1. Build StoryGenerator.jsx
   2. Import StoryGenerator in App.jsx
   3. Add the / route in App.jsx
   4. App can now render StoryGenerator at the home page
   ```

   After the component exists, import it in `App.jsx`:

   ```jsx
   import StoryGenerator from "./components/StoryGenerator"
   ```

   Then add the home route so `App.jsx` can render `StoryGenerator`:

   ```jsx
   <Route path="/" element={<StoryGenerator />} />
   ```

   This means the root URL becomes the story creation screen:

   ```text
   /
   ```

   `StoryGenerator` imports the UI components it coordinates:

   ```jsx
   import ThemeInput from "./ThemeInput"
   import LoadingStatus from "./LoadingStatus"
   ```

   It also imports `useNavigate()` so it can move the user to the playable story route after generation completes:

   ```jsx
   const navigate = useNavigate()
   ```

   The component tracks generation state:

   ```jsx
   const [theme, setTheme] = useState("")
   const [jobId, setJobId] = useState(null)
   const [jobStatus, setJobStatus] = useState(null)
   const [error, setError] = useState(null)
   const [loading, setLoading] = useState(false)
   ```

   `generateStory()` is called by `ThemeInput` after the user submits a valid theme:

   ```jsx
   <ThemeInput onSubmit={generateStory} />
   ```

   It sends the theme to the backend:

   ```jsx
   axios.post(`${API_BASE_URL}/stories/create`, {
     theme: selectedTheme,
   })
   ```

   The backend returns a job response with `job_id` and `status`. The frontend stores those values and immediately checks the job status:

   ```jsx
   setJobId(job_id)
   setJobStatus(status)
   pollJobStatus(job_id)
   ```

   `pollJobStatus()` checks the backend job endpoint:

   ```jsx
   axios.get(`${API_BASE_URL}/jobs/${id}`)
   ```

   If the job is completed, the backend response includes `story_id`. The frontend then navigates to the story page:

   ```jsx
   navigate(`/story/${id}`)
   ```

   The polling `useEffect()` keeps checking the job every 5 seconds while the job is still in progress:

   ```jsx
   if (jobId && jobStatus === "in_progress") {
     pollingInterval = setInterval(() => {
       pollJobStatus(jobId)
     }, 5000)
   }
   ```

   The cleanup function stops polling when the component unmounts or when the polling condition changes:

   ```jsx
   return () => {
     if (pollingInterval) {
       clearInterval(pollingInterval)
     }
   }
   ```

   Error fixed in this step:

   ```text
   The component called pollJobStatus(), but the function was defined as PollJobStatus().
   JavaScript is case-sensitive, so pollJobStatus and PollJobStatus are different names.
   The function was renamed consistently to pollJobStatus.
   It was also wrapped in useCallback so useEffect can safely depend on it.
   ```

   Complete flow:

   ```text
   user visits /
   -> App renders StoryGenerator
   -> StoryGenerator shows ThemeInput
   ```

   Theme input branch:

   ```text
   user submits theme
   -> if theme is empty
   -> ThemeInput shows local validation error
   -> no backend request is sent
   ```

   Valid theme branch:

   ```text
   user submits valid theme
   -> ThemeInput calls generateStory(theme)
   -> StoryGenerator sets loading true
   -> StoryGenerator clears old error
   -> StoryGenerator stores selected theme
   -> POST /api/stories/create
   ```

   Create-job failure branch:

   ```text
   POST /api/stories/create fails
   -> loading becomes false
   -> error becomes "Failed to generate story: ..."
   -> error message is shown
   -> Try Again button can reset state
   ```

   Create-job success branch:

   ```text
   POST /api/stories/create succeeds
   -> backend returns job_id and initial status
   -> StoryGenerator stores jobId
   -> StoryGenerator stores jobStatus
   -> pollJobStatus(job_id) runs immediately
   ```

   In-progress branch:

   ```text
   pollJobStatus calls GET /api/jobs/{job_id}
   -> backend returns status "in_progress"
   -> jobStatus becomes in_progress
   -> useEffect sees jobId and jobStatus === "in_progress"
   -> setInterval starts
   -> pollJobStatus(jobId) runs every 5 seconds
   -> LoadingStatus stays visible
   ```

   Polling cleanup branch:

   ```text
   jobStatus changes or component unmounts
   -> useEffect cleanup runs
   -> clearInterval(pollingInterval)
   -> old polling interval stops
   ```

   Completed branch:

   ```text
   GET /api/jobs/{job_id}
   -> backend returns status "completed" and story_id
   -> pollJobStatus calls fetchStory(story_id)
   -> fetchStory sets loading false
   -> fetchStory sets jobStatus completed
   -> navigate("/story/{story_id}")
   -> App renders StoryLoader for /story/:id
   -> StoryLoader calls GET /api/stories/{story_id}/complete
   -> StoryGame displays the playable story
   ```

   Failed-job branch:

   ```text
   GET /api/jobs/{job_id}
   -> backend returns status "failed" or an error value
   -> StoryGenerator stores the backend error message
   -> loading becomes false
   -> error message is shown
   -> Try Again button can reset state
   ```

   Polling 404 branch:

   ```text
   GET /api/jobs/{job_id} returns 404
   -> current code ignores this specific error
   -> no error message is shown
   -> current loading/status state stays as-is
   ```

   Polling non-404 error branch:

   ```text
   GET /api/jobs/{job_id} fails with a non-404 error
   -> StoryGenerator stores "Failed to check story status: ..."
   -> loading becomes false
   -> error message is shown
   ```

   Reset branch:

   ```text
   user clicks Try Again
   -> reset clears jobId
   -> reset clears jobStatus
   -> reset clears error
   -> reset clears theme
   -> reset sets loading false
   -> ThemeInput appears again
   ```

   [Back to TOC](#table-of-contents)
