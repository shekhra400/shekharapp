# ShekharApp

A minimal Python REST API built with FastAPI.

Current scope: one endpoint only.

- `GET /health`

## Tech Stack

- Python 3.13 (latest stable major release target)
- [uv](https://docs.astral.sh/uv/) for environment, dependency, and package management
- FastAPI + Uvicorn
- pytest for tests

## Project Layout

```text
shekharapp/
├── .python-version
├── pyproject.toml
├── README.md
├── src/
│   └── shekharapp/
│       ├── __init__.py
│       └── main.py
└── tests/
    └── test_health.py
```

## Prerequisites

1. Install `uv`.
2. Ensure Python 3.13 is available (uv can install it for you).

### Install uv

macOS/Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify:

```bash
uv --version
```

## Getting Started

Run commands from the project root (`shekharapp/`).

### 1) Create/sync the environment and dependencies

```bash
uv sync --dev
```

### 2) Configure JWT secret for secure routes

Routes under `/secure-*` require a valid JWT in the `Authorization: Bearer <token>` header.

Set the secret used to verify JWTs:

```bash
export JWT_SECRET_KEY="replace-with-a-strong-secret"
```

What this does:

- Creates a project virtual environment (`.venv`) if missing
- Installs runtime dependencies from `pyproject.toml`
- Installs dev dependencies (`pytest`, `httpx`)
- Generates/updates `uv.lock`

If Python 3.13 is not installed locally, install it with uv:

```bash
uv python install 3.13
uv sync --dev
```

## Run the API

### Option A: Recommended dev server command

```bash
uv run uvicorn shekharapp.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:

- `http://127.0.0.1:8000`

Swagger/OpenAPI docs:

- `http://127.0.0.1:8000/docs`
- `http://127.0.0.1:8000/redoc`

### Health check

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{
  "status": "ok",
  "service": "shekharapp"
}
```

## Run Tests

```bash
uv run pytest
```

Verbose mode:

```bash
uv run pytest -v
```

## Build the Application Package

This project is package-ready and uses `hatchling` as the build backend.

Build sdist + wheel:

```bash
uv build
```

Artifacts are generated in:

- `dist/`

You should typically see:

- `dist/shekharapp-0.1.0.tar.gz`
- `dist/shekharapp-0.1.0-py3-none-any.whl`

## Run with Docker

Build the image from the project root:

```bash
docker build -t shekharapp:latest .
```

Run the container:

```bash
docker run --rm -p 8000:8000 shekharapp:latest
```

Test the health endpoint:

```bash
curl http://127.0.0.1:8000/health
```

Stop the container with `Ctrl+C` in the terminal where it is running.

## Run with Docker Compose (Short Command + Live Reload)

This project includes a Compose file for local development:

- `docker-compose.yml`

Start app with auto-reload using one command:

```bash
docker compose up --build
```

Run in detached mode:

```bash
docker compose up --build -d
```

Stop containers:

```bash
docker compose down
```

What this gives you:

- Short command instead of long `docker run`
- Source mounted from `./src` into container (`/app/src`)
- Uvicorn reload enabled, so Python code changes are reflected automatically

## GitHub Actions CI

This project includes a workflow at:

- `.github/workflows/ci.yml`

The workflow runs on every push and pull request and performs:

- Dependency sync with `uv`
- Tests (`pytest`)
- Python package build (`uv build`)
- Docker image build (`docker build`)

## Dependency Management with uv

Add a runtime dependency:

```bash
uv add <package-name>
```

Add a dev dependency:

```bash
uv add --dev <package-name>
```

Remove a dependency:

```bash
uv remove <package-name>
```

Re-lock dependencies (if needed):

```bash
uv lock
```

## Common Troubleshooting

### `uv: command not found`

- Restart your shell after installation, or source your shell profile.
- Confirm uv path is in `PATH`.

### Python version mismatch

Check active Python:

```bash
uv run python --version
```

Install expected version and re-sync:

```bash
uv python install 3.13
uv sync --dev
```

### Port already in use

Use a different port:

```bash
uv run uvicorn shekharapp.main:app --host 0.0.0.0 --port 8001 --reload
```

## Next Enhancements (Optional)

- Add a readiness endpoint (`/ready`) and liveness endpoint (`/live`)
- Add CI for linting and tests
- Add containerization using Docker
