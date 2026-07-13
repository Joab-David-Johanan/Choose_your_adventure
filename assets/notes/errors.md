# Project Error Notes

<a id="table-of-contents"></a>

## Table of Contents

- [Error 1: No Module Named Backend](#error-1-no-module-named-backend)
- [Error 2: Env Variable Name Mismatch](#error-2-env-variable-name-mismatch)
- [Error 3: ALLOWED_ORIGINS Type Mismatch](#error-3-allowed-origins-type-mismatch)
- [Error 4: List Env Value JSON Decode Error](#error-4-list-env-value-json-decode-error)
- [Error 5: SessionLocal Import Mismatch](#error-5-sessionlocal-import-mismatch)
- [Error 6: SQLAlchemy DateTime Import Typo](#error-6-sqlalchemy-datetime-import-typo)
- [Error 7: Missing Sessions Table For Foreign Key](#error-7-missing-sessions-table-for-foreign-key)
- [Error 8: API Request Shows Extra Fields](#error-8-api-request-shows-extra-fields)
- [Error 9: Background Job Returns Pending](#error-9-background-job-returns-pending)
- [Error 10: SQLite Table Missing Column](#error-10-sqlite-table-missing-column)
- [Error 11: Git Bash Basic Commands Not Found](#error-11-git-bash-basic-commands-not-found)
- [Error 12: PowerShell Profile Warning](#error-12-powershell-profile-warning)
- [Error 13: Created At And Completed At Times Look Different](#error-13-created-at-and-completed-at-times-look-different)
- [Error 14: Response Validation Failed Because Created At Was None](#error-14-response-validation-failed-because-created-at-was-none)
- [Error 15: OpenAI Missing Credentials Even Though Config Loaded The Key](#error-15-openai-missing-credentials-even-though-config-loaded-the-key)

---

<a id="error-1-no-module-named-backend"></a>

1. **No Module Named Backend**

   Error:

   ```text
   ModuleNotFoundError: No module named 'backend'
   ```

   Example import:

   ```python
   from backend.db.database import base
   ```

   Why it happened:

   Python can only import a package if the parent folder of that package is on the Python import path.

   If the terminal is already inside the `backend` folder and the app is run like this:

   ```bash
   uvicorn main:app --reload
   ```

   Python sees folders such as `core`, `db`, `models`, and `routers`, but it does not see a child folder named `backend`.

   Correct mental model:

   ```text
   Running from project root -> use backend.db.database
   Running from backend folder -> use db.database
   ```

   Fix:

   Use one consistent import style.

   Option 1, run from project root:

   ```bash
   uvicorn backend.main:app --reload
   ```

   ```python
   from backend.db.database import base
   ```

   Option 2, run from inside `backend`:

   ```bash
   uvicorn main:app --reload
   ```

   ```python
   from db.database import base
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-2-env-variable-name-mismatch"></a>

2. **Env Variable Name Mismatch**

   Symptom:

   A value from `.env` does not load into the `Settings` class.

   Example:

   ```env
   ALLOWED_ORGINS=http://localhost:3000
   ```

   But the config expects:

   ```python
   ALLOWED_ORIGINS: str
   ```

   Why it happened:

   `.env` keys must match the field names in the settings class exactly. Spelling, underscores, and casing matter when `case_sensitive = True`.

   Fix:

   Make the `.env` key match the settings field:

   ```env
   ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
   ```

   Learning:

   ```text
   .env variable name -> Settings field name -> app reads settings.FIELD_NAME
   ```

   If any name in that chain does not match, the app may load the wrong value or fail validation.

   [Back to TOC](#table-of-contents)

---

<a id="error-3-allowed-origins-type-mismatch"></a>

3. **ALLOWED_ORIGINS Type Mismatch**

   Error:

   ```text
   ALLOWED_ORIGINS
   Input should be a valid string
   input_type=list
   ```

   Code pattern that caused it:

   ```python
   ALLOWED_ORIGINS: str = ""

   @field_validator("ALLOWED_ORIGINS", mode="before")
   def parse_allowed_origins(cls, v: str) -> List[str]:
       return [origin.strip() for origin in v.split(",") if origin.strip()]
   ```

   Why it happened:

   The field was declared as a string:

   ```python
   ALLOWED_ORIGINS: str
   ```

   But the validator returned a list:

   ```python
   ["http://localhost:3000", "http://localhost:5173"]
   ```

   Pydantic then checked the final value against the declared type and rejected it because a list is not a string.

   Fix:

   Either keep the field as a string and expose a parsed property:

   ```python
   ALLOWED_ORIGINS: str = ""

   @property
   def allowed_origins_list(self) -> List[str]:
       return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]
   ```

   Or declare the field as a list and handle pydantic-settings decoding correctly.

   Learning:

   ```text
   Validator output must match the field's final type.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-4-list-env-value-json-decode-error"></a>

4. **List Env Value JSON Decode Error**

   Error:

   ```text
   SettingsError: error parsing value for field "ALLOWED_ORIGINS"
   json.decoder.JSONDecodeError: Expecting value
   ```

   Code pattern:

   ```python
   ALLOWED_ORIGINS: List[str] = []
   ```

   `.env` value:

   ```env
   ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
   ```

   Why it happened:

   In `pydantic-settings`, complex types like `list[str]` are normally decoded from JSON.

   This JSON format would be valid:

   ```env
   ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:5173"]
   ```

   But this comma-separated format is not JSON:

   ```env
   ALLOWED_ORIGINS=http://localhost:3000,http://localhost:5173
   ```

   Fix:

   Use a raw string plus a parsing property:

   ```python
   ALLOWED_ORIGINS: str = ""

   @property
   def allowed_origins_list(self) -> List[str]:
       return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]
   ```

   Or use `NoDecode` with `Annotated` if you want a `field_validator` to receive the raw string before JSON decoding.

   Learning:

   ```text
   list[str] in pydantic-settings expects JSON unless decoding is customized.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-5-sessionlocal-import-mismatch"></a>

5. **SessionLocal Import Mismatch**

   Error:

   ```text
   ImportError: cannot import name 'SessionLocal' from 'db.database'
   Did you mean: 'sessionLocal'?
   ```

   Router import:

   ```python
   from db.database import get_db, SessionLocal
   ```

   Database file:

   ```python
   sessionLocal = sessionmaker(...)
   ```

   Why it happened:

   Python names are case-sensitive. These are different names:

   ```text
   SessionLocal
   sessionLocal
   ```

   Fix:

   Use one exact name everywhere. The common SQLAlchemy convention is:

   ```python
   SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
   ```

   And:

   ```python
   db = SessionLocal()
   ```

   Learning:

   ```text
   Import names must match the exported variable name exactly.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-6-sqlalchemy-datetime-import-typo"></a>

6. **SQLAlchemy DateTime Import Typo**

   Error:

   ```text
   ImportError: cannot import name 'Datetime' from 'sqlalchemy'
   Did you mean: 'DateTime'?
   ```

   Incorrect code:

   ```python
   from sqlalchemy import Datetime
   ```

   Correct code:

   ```python
   from sqlalchemy import DateTime
   ```

   Why it happened:

   SQLAlchemy uses `DateTime` with a capital `T`. `Datetime` is not a valid SQLAlchemy type.

   Fix:

   ```python
   created_at = Column(DateTime(timezone=True), server_default=func.now())
   ```

   Learning:

   ```text
   Library class names must match exact capitalization.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-7-missing-sessions-table-for-foreign-key"></a>

7. **Missing Sessions Table For Foreign Key**

   Error:

   ```text
   sqlalchemy.exc.NoReferencedTableError:
   Foreign key associated with column 'stories.session_id'
   could not find table 'sessions'
   ```

   Model code:

   ```python
   session_id = Column(Integer, ForeignKey("sessions.id"))
   ```

   Why it happened:

   This tells SQLAlchemy:

   ```text
   stories.session_id must reference sessions.id
   ```

   But there was no SQLAlchemy model/table with:

   ```python
   __tablename__ = "sessions"
   ```

   So SQLAlchemy could not create the foreign key relationship.

   Fix:

   Either create a real `Session` model/table:

   ```python
   class Session(base):
       __tablename__ = "sessions"
       id = Column(Integer, primary_key=True)
   ```

   Or, if the app uses cookie-based UUID strings, store the session id as a plain string:

   ```python
   session_id = Column(String, index=True)
   ```

   Learning:

   ```text
   ForeignKey("some_table.id") requires some_table to exist in SQLAlchemy metadata.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-8-api-request-shows-extra-fields"></a>

8. **API Request Shows Extra Fields**

   Symptom:

   Swagger showed the create story request body as:

   ```json
   {
     "title": "string",
     "session_id": "string",
     "theme": "string"
   }
   ```

   But the endpoint only needed `theme`.

   Why it happened:

   The request schema inherited from a base schema that already had `title` and `session_id`.

   Example:

   ```python
   class StoryBase(BaseModel):
       title: str
       session_id: Optional[str] = None

   class CreateStoryRequest(StoryBase):
       theme: str
   ```

   That makes `CreateStoryRequest` contain all fields from `StoryBase` plus `theme`.

   Fix:

   Create a separate request schema for the create endpoint:

   ```python
   class CreateStoryRequest(BaseModel):
       theme: str
   ```

   Learning:

   ```text
   Schema inheritance copies fields into child schemas.
   ```

   Use inheritance only when the child API contract should truly include all parent fields.

   [Back to TOC](#table-of-contents)

---

<a id="error-9-background-job-returns-pending"></a>

9. **Background Job Returns Pending**

   Symptom:

   The create story API returned:

   ```json
   {
     "job_id": "dd306cad-7c52-4836-a6c9-3567148a2c1b",
     "status": "pending",
     "story_id": null,
     "completed_at": null,
     "error": null
   }
   ```

   Why it happened:

   This was not actually a bug. The endpoint creates a job, schedules a background task, and returns immediately.

   Flow:

   ```text
   create job with status="pending"
   -> commit job
   -> schedule generate_story_task
   -> return response immediately
   -> background task updates status later
   ```

   Correct mental model:

   ```text
   POST /stories/create starts the work.
   GET /jobs/{job_id} checks the work.
   ```

   Fix:

   Call the job status endpoint after creating the job:

   ```http
   GET /jobs/{job_id}
   ```

   Learning:

   ```text
   BackgroundTasks run after the response is prepared, so the first response can still show pending.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-10-sqlite-table-missing-column"></a>

10. **SQLite Table Missing Column**

   Error:

   ```text
   sqlite3.OperationalError: table story_jobs has no column named completed_at
   ```

   SQLAlchemy tried to insert:

   ```sql
   INSERT INTO story_jobs (..., completed_at)
   VALUES (...)
   ```

   Why it happened:

   The Python model expected a column named:

   ```python
   completed_at
   ```

   But the existing SQLite table was created earlier with a different schema, likely before this column existed or when the column had another name.

   Important detail:

   ```python
   base.metadata.create_all(bind=engine)
   ```

   creates missing tables, but it does not update existing tables.

   Fix options:

   For early development:

   ```text
   Delete database.db and let create_all() recreate the current schema.
   ```

   Manual SQL migration:

   ```sql
   ALTER TABLE story_jobs ADD COLUMN completed_at DATETIME;
   ```

   Migration-system fix:

   ```text
   Use migration scripts to track schema changes over time.
   ```

   Learning:

   ```text
   SQLAlchemy model = desired schema.
   Existing database table = actual schema.
   Errors happen when desired schema and actual schema drift apart.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-11-git-bash-basic-commands-not-found"></a>

11. **Git Bash Basic Commands Not Found**

   Error:

   ```text
   bash: sed: command not found
   bash: ls: command not found
   ```

   Why it happened:

   `ls` and `sed` are not Bash syntax. They are executable programs that Git Bash finds through its `PATH`.

   If Git Bash opens but cannot find `ls`, `sed`, `cat`, or similar tools, then Git Bash's Unix tool directories are missing from `PATH`, or the Git for Windows installation is damaged.

   Expected Git Bash paths include:

   ```text
   /usr/bin
   /bin
   /mingw64/bin
   ```

   Fix:

   Check the path:

   ```bash
   echo $PATH
   ```

   Try calling `ls` directly:

   ```bash
   /usr/bin/ls
   ```

   If direct paths work, fix the shell `PATH`. If they do not work, reinstall Git for Windows.

   Learning:

   ```text
   Bash is the shell.
   ls, sed, grep, cat are external commands found through PATH.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-12-powershell-profile-warning"></a>

12. **PowerShell Profile Warning**

   Warning:

   ```text
   File C:\Users\joabd\Documents\WindowsPowerShell\profile.ps1 cannot be loaded
   because running scripts is disabled on this system.
   ```

   Why it happened:

   PowerShell tried to load the user's profile script:

   ```text
   profile.ps1
   ```

   But the current PowerShell execution policy does not allow scripts to run.

   Why it did not break the project:

   This warning appeared before command output, but the commands still ran. It was a shell startup warning, not a Python/FastAPI application error.

   Fix:

   Either ignore it if commands still work, or change PowerShell execution policy if you intentionally want the profile script to run.

   Learning:

   ```text
   Shell startup warnings can look scary, but they are separate from application runtime errors.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-13-created-at-and-completed-at-times-look-different"></a>

13. **Created At And Completed At Times Look Different**

   Symptom:

   The API returned timestamps that looked several hours apart:

   ```json
   {
     "created_at": "2026-07-11T04:44:41",
     "completed_at": "2026-07-11T10:14:41.553024"
   }
   ```

   Why it happened:

   `created_at` was generated by the database:

   ```python
   created_at = Column(DateTime(timezone=True), server_default=func.now())
   ```

   In SQLite, `func.now()` commonly stores a UTC-style timestamp.

   `completed_at` was generated by Python:

   ```python
   job.completed_at = datetime.now()
   ```

   `datetime.now()` uses the local machine time. In this environment, local time is Asia/Calcutta, which is UTC+05:30.

   So these two values can represent the same real-world moment:

   ```text
   04:44 UTC + 05:30 = 10:14 IST
   ```

   Fix:

   Use one consistent time strategy across the app.

   Common approach:

   ```text
   Store all timestamps in UTC.
   Convert to local time only in the frontend or UI.
   ```

   Example Python UTC timestamp:

   ```python
   from datetime import datetime, timezone

   datetime.now(timezone.utc)
   ```

   Learning:

   ```text
   Do not mix database-generated timestamps and local Python timestamps unless they are normalized to the same timezone.
   ```

   [Back to TOC](#table-of-contents)

---

<a id="error-14-response-validation-failed-because-created-at-was-none"></a>

14. **Response Validation Failed Because Created At Was None**

   Error:

   ```text
   fastapi.exceptions.ResponseValidationError: 1 validation error:
   {'type': 'datetime_type', 'loc': ('response', 'created_at'),
   'msg': 'Input should be a valid datetime', 'input': None}
   ```

   Why it happened:

   The route had a response model:

   ```python
   @router.post("/create", response_model=StoryJobResponse)
   ```

   And `StoryJobResponse` expected:

   ```python
   created_at: datetime
   ```

   But the `StoryJob` object returned by `create_story()` had:

   ```python
   created_at = None
   ```

   FastAPI validates the returned object against the declared response schema before sending JSON to the client. Since `None` is not a valid `datetime`, FastAPI rejected the response.

   Fix:

   Ensure the job has a real timestamp before returning it.

   Database-side default:

   ```python
   created_at = Column(DateTime(timezone=True), server_default=func.now())
   ```

   Python-side value when creating the job:

   ```python
   job = StoryJob(
       job_id=job_id,
       session_id=session_id,
       theme=request.theme,
       status="pending",
       created_at=datetime.now(),
   )
   ```

   Refresh after commit so SQLAlchemy has the latest database-generated values:

   ```python
   db.commit()
   db.refresh(job)
   ```

   Learning:

   ```text
   FastAPI response_model validates outgoing data, not just incoming data.
   ```

   If the schema says a field is required, the returned object must actually contain a valid value for that field.

   [Back to TOC](#table-of-contents)

---

<a id="error-15-openai-missing-credentials-even-though-config-loaded-the-key"></a>

15. **OpenAI Missing Credentials Even Though Config Loaded The Key**

   Error:

   ```text
   Missing credentials. Please pass an `api_key`, `workload_identity`,
   `admin_api_key`, or set the `OPENAI_API_KEY` or `OPENAI_ADMIN_KEY`
   environment variable.
   ```

   Why it happened:

   The app's Pydantic settings successfully loaded:

   ```python
   settings.OPENAI_API_KEY
   ```

   But the LLM client was created without passing that key:

   ```python
   return ChatOpenAI(
       model_name=settings.OPENAI_MODEL_NAME,
       temperature=settings.OPENAI_TEMPERATURE,
       max_tokens=settings.OPENAI_MAX_TOKENS,
   )
   ```

   `ChatOpenAI` did not automatically know about the value stored in the `settings` object. It either needs the key passed directly or needs the real process environment variable `OPENAI_API_KEY` to be set.

   Fix:

   Pass the loaded config value into the client:

   ```python
   return ChatOpenAI(
       model_name=settings.OPENAI_MODEL_NAME,
       api_key=settings.OPENAI_API_KEY,
       temperature=settings.OPENAI_TEMPERATURE,
       max_tokens=settings.OPENAI_MAX_TOKENS,
   )
   ```

   Also keep the `.env` key clean:

   ```env
   OPENAI_API_KEY=sk-your-key-here
   ```

   Avoid this:

   ```env
   OPENAI_API_KEY= "sk-your-key-here"
   ```

   Learning:

   ```text
   Loading a secret into app config is not the same as passing it to the client that needs it.
   ```

   Flow:

   ```text
   .env -> Settings -> settings.OPENAI_API_KEY -> ChatOpenAI(api_key=...)
   ```

   Security note:

   ```text
   If an API key is pasted into chat, logs, or committed files, rotate it and replace it.
   ```

   [Back to TOC](#table-of-contents)
