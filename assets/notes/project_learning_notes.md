# Project Learning Notes

Q1. What is a frontend?

> **The frontend is the user-facing part of an application: the interface that runs in the browser or client device and lets users view information, enter data, and interact with the system.**
>
> Intuitively, the frontend is what the user sees and touches. It turns application data into screens, buttons, forms, navigation, feedback messages, and visual states.
>
> Examples:
>
> - A web page built with HTML, CSS, and JavaScript.
> - A React screen that shows a list of adventure choices.
> - A form where a user types their name before starting a game.
> - A button that sends the user's selected option to the backend.

Q2. What is a backend?

> **The backend is the server-side part of an application that receives requests, runs business logic, manages data, and returns responses to clients such as frontends or other services.**
>
> Intuitively, the backend is the part behind the scenes. It decides what should happen when the user does something, validates input, stores or retrieves information, and protects rules that should not live only in the browser.
>
> Examples:
>
> - A FastAPI app that receives a story choice and returns the next scene.
> - A database query that loads a saved game.
> - Authentication logic that checks whether a user is allowed to access something.
> - Validation that rejects invalid input before it reaches the database.

Q3. What is an API?

> **An API, or Application Programming Interface, is a defined contract that allows one piece of software to communicate with another by sending requests and receiving structured responses.**
>
> Intuitively, an API is a controlled doorway into an application. Instead of exposing all internal code, the backend exposes specific routes, inputs, and outputs that other programs can use.
>
> Examples:
>
> - `GET /health` returns whether the server is running.
> - `POST /choices` accepts a user's choice and returns the next story state.
> - A frontend calling a backend endpoint with JSON.
> - A weather app using a third-party API to fetch forecast data.

Q4. How does FastAPI work?

> **FastAPI is a Python web framework for building APIs by declaring routes, request/response models, and application logic with standard Python functions and type hints.**
>
> Intuitively, FastAPI lets you describe what URLs your backend should respond to, what data each route expects, and what response it should return. When a request arrives, FastAPI matches the request to the correct route function, validates the input, runs your code, and sends back a structured response.
>
> Basic flow:
>
> - A client, such as a browser or frontend, sends an HTTP request.
> - FastAPI checks which route matches the request path and method.
> - FastAPI reads parameters, JSON bodies, headers, or query values.
> - Type hints and models help validate and convert the incoming data.
> - Your route function runs the application logic.
> - FastAPI serializes the result into a response, commonly JSON.
>
> Architecture reasoning:
>
> - FastAPI is usually the backend boundary of the application.
> - The frontend should call FastAPI routes instead of directly accessing backend logic or databases.
> - Route functions should stay focused on request handling.
> - Larger applications often separate routing, business logic, data models, and database access into different modules.
> - This separation makes the system easier to test, change, and understand as the project grows.

Q5. What is a router in FastAPI, and how does this project's router flow work?

> **A router in FastAPI is a modular group of related API endpoints that can be registered on the main application with a shared prefix, tags, dependencies, and response behavior.**
>
> Intuitively, routers keep the API organized. Instead of placing every endpoint in `main.py`, each feature area gets its own file. In this project, story-related routes live in `routers/story.py`, and job-status routes live in `routers/job.py`.
>
> In `main.py`, the routers are attached to the app:
>
> ```python
> app.include_router(story.router, prefix=settings.API_PREFIX)
> app.include_router(job.router, prefix=settings.API_PREFIX)
> ```
>
> Since `settings.API_PREFIX` is `/api`, the final routes become:
>
> ```text
> /api/stories/create
> /api/jobs/{job_id}
> /api/stories/{story_id}/complete
> ```
>
> Story creation flow:
>
> ```text
> client sends POST /api/stories/create
> -> FastAPI validates the body with CreateStoryRequest
> -> get_db creates a database session
> -> get_session_id reads or creates a session cookie
> -> create_story creates a StoryJob with pending status
> -> database commits the job
> -> background_tasks schedules generate_story_task
> -> API immediately returns StoryJobResponse
> ```
>
> Background task flow:
>
> ```text
> generate_story_task starts after the response
> -> creates its own database session with SessionLocal
> -> finds the StoryJob by job_id
> -> changes status to in_progress
> -> later changes status to completed or failed
> -> stores completed_at or error
> ```
>
> Job status flow:
>
> ```text
> client calls GET /api/jobs/{job_id}
> -> get_job_status queries StoryJob
> -> if no job exists, FastAPI returns 404
> -> if the job exists, FastAPI returns StoryJobResponse
> ```
>
> Architecture reasoning:
>
> - `main.py` owns application setup and router registration.
> - `routers/story.py` owns story API behavior.
> - `routers/job.py` owns job-status API behavior.
> - `schemas` define what the API accepts and returns.
> - `models` define how data is stored in the database.
> - `db` provides database sessions and connection setup.
>
> This separation keeps request handling, validation, persistence, and application startup from being tangled together.

Q6. Why use project-level formatter configuration?

> **Project-level formatter configuration defines code style rules inside the repository so every editor, developer, and command-line formatter can apply the same formatting consistently.**
>
> Intuitively, this means the project decides how code should look instead of each machine or VS Code profile making its own formatting choices. For this backend, Ruff reads formatter rules from `backend/pyproject.toml`.
>
> Install Ruff:
>
> ```bash
> uv add --dev ruff
> ```
>
> Project-level config:
>
> ```toml
> [tool.ruff]
> line-length = 100
>
> [tool.ruff.format]
> quote-style = "double"
> indent-style = "space"
> line-ending = "auto"
> ```
>
> `line-length = 100` controls when Ruff wraps long code. This can make function signatures, chained method calls, and nested expressions easier to read than an overly narrow formatter.
>
> Run formatting manually:
>
> ```bash
> uv run ruff format .
> ```
>
> VS Code settings:
>
> ```json
> {
>   "[python]": {
>     "editor.defaultFormatter": "charliermarsh.ruff",
>     "editor.formatOnSave": true
>   }
> }
> ```
>
> Flow:
>
> ```text
> pyproject.toml stores formatter rules
> -> Ruff reads those rules
> -> VS Code uses Ruff on save
> -> command line uses the same rules with uv run ruff format .
> -> code style stays consistent across the project
> ```
>
> Architecture reasoning:
>
> - Formatter config belongs in the project so style is shared.
> - VS Code should delegate Python formatting to the project formatter.
> - Manual formatting commands should produce the same result as format-on-save.
> - Consistent formatting reduces visual noise and makes code reviews focus on behavior instead of spacing.

Q7. How does the LLM story generation flow work in this project?

> **The LLM story generation flow is the pipeline that turns a user-provided theme into a validated, structured, database-backed choose-your-own-adventure story.**
>
> Intuitively, the backend does not just ask the LLM for random text and store whatever comes back. It gives the model a strict prompt, defines the expected output shape with Pydantic, parses the model response into that shape, and then saves the story into SQLAlchemy database models.
>
> Step 1: `core/prompts.py`
>
> `STORY_PROMPT` tells the LLM what kind of story to write. It defines the role, branching requirements, ending rules, and output expectations.
>
> The key placeholder is:
>
> ```python
> {format_instructions}
> ```
>
> This is filled by the parser so the model knows the exact JSON structure it should return.
>
> Step 2: `core/models.py`
>
> `StoryLLM`, `StoryNodeLLM`, and `StoryOptionLLM` describe the expected LLM output.
>
> `StoryLLM` is the top-level story structure. It contains the story title and root node.
>
> `StoryNodeLLM` represents one story scene. It contains the scene content, ending flags, and possible options.
>
> `StoryOptionLLM` represents one choice. It contains the option text and the next node that choice leads to.
>
> These models are different from database models. They validate the LLM response before the backend converts it into database rows.
>
> Step 3: `core/story_generator.py`
>
> `StoryGenerator` connects the prompt, OpenAI model, parser, and database.
>
> `_get_llm()` creates the `ChatOpenAI` client using values from `settings`, including the model name, API key, temperature, and max token limit.
>
> `generate_story()` builds the prompt, injects parser format instructions, calls the LLM, extracts the response text, and parses it into `StoryLLM`.
>
> Then it creates a `Story` database row for the title and session. After that, `_process_story_node()` recursively converts each generated story node into a `StoryNode` database row.
>
> Step 4: `routers/story.py`
>
> The story router uses the generator inside the background task:
>
> ```python
> story = StoryGenerator.generate_story(db, session_id=session_id, theme=theme)
> ```
>
> The API route creates a `StoryJob` first and returns the `job_id` immediately. The actual story generation runs in the background, then updates the job to `completed` or `failed`.
>
> Full flow:
>
> ```text
> client sends theme to POST /api/stories/create
> -> router creates StoryJob with pending status
> -> background task starts
> -> job status becomes in_progress
> -> StoryGenerator builds prompt
> -> PydanticOutputParser adds format instructions
> -> LLM returns JSON-like story text
> -> parser converts text into StoryLLM
> -> Story row is saved
> -> StoryNode rows are saved recursively
> -> job receives story_id
> -> job status becomes completed
> -> client can fetch job status and then the complete story
> ```
>
> Architecture reasoning:
>
> - `prompts.py` owns instructions given to the LLM.
> - `core/models.py` owns the expected LLM output structure.
> - `story_generator.py` owns generation, parsing, and database conversion.
> - `routers/story.py` owns HTTP request handling and background task orchestration.
> - SQLAlchemy models own how the final generated story is stored.
> - Pydantic schemas own how the API receives and returns data.
