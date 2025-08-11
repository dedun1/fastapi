# FastAPI → PostgreSQL Migration (Beginner-Friendly)

## What changed (high level)
- **MongoDB** code removed. Replaced with **SQLAlchemy** (talks to PostgreSQL).
- New ORM models live at `fastapi1/fastapi1/models/orm_models.py`.
- Request/response **Pydantic** schemas still live in `fastapi1/fastapi1/models/`.
- Repositories now use SQLAlchemy Sessions.
- Swagger UI is built-in at **`/docs`** (and `/redoc`).

## Install PostgreSQL and a GUI
1. **Install PostgreSQL** (Windows/Mac/Linux). During setup set a password for user `postgres` (default superuser).
2. Pick a GUI (any one of these is fine):
   - **pgAdmin 4** (official, free)
   - **DBeaver Community** (free, multi‑DB)
   - **TablePlus** (polished, paid/free tier)
3. Create a database named **`fastapi1`**.

## Configure the app to talk to Postgres
Set the environment variable **`POSTGRES_URL`** (or edit the default in code) to something like:

```
postgresql+psycopg2://postgres:YOURPASSWORD@localhost:5432/fastapi1
```

Ways to set it:
- **Windows (PowerShell):**
  ```powershell
  $env:POSTGRES_URL="postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi1"
  ```
- **macOS/Linux (bash/zsh):**
  ```bash
  export POSTGRES_URL="postgresql+psycopg2://postgres:postgres@localhost:5432/fastapi1"
  ```

> The app reads `postgres_url` via `pydantic-settings` in `databases/db.py`. If `POSTGRES_URL` is present, it will use it.

## Install Python deps
```bash
python -m venv .venv
# activate your venv...
pip install -r requirements_postgres.txt
```

## Run the API
```bash
uvicorn fastapi1.main:app --reload
```
- Visit **http://127.0.0.1:8000/docs** for Swagger.
- Visit **http://127.0.0.1:8000/** for a hello message.

## Tables
On first run, the app auto‑creates two tables:
- `users` (id, name, age, email, created_at)
- `professors` (id, name, age, email, created_at)

## Example requests (Swagger can do this for you)
```bash
# create a user
curl -X POST http://127.0.0.1:8000/users/ -H "Content-Type: application/json" -d '{"name":"Alice","age":30,"email":"alice@example.com"}'

# list users
curl http://127.0.0.1:8000/users/
```

## Common errors
- **psycopg2.OperationalError: FATAL:  database "fastapi1" does not exist**  
  → Create it in pgAdmin/DBeaver: right‑click Databases → Create → Database.
- **connection refused**  
  → PostgreSQL service not running. Start it (pg_ctl / Services app).

## Where to change things later
- Add fields: update `models/orm_models.py` (SQL), and the Pydantic `models/*.py` (API).
- More endpoints: see `routes/*.py` and `controllers/*.py`.
```

