# AGENTS.md

## Purpose
This file provides generic working context for coding agents in this repository.
It consolidates local frontend and backend instruction files.

## Scope
- Applies to work in this repository unless a task-specific instruction overrides it.
- Follow instruction files under `.github/instructions/` as the source of truth.

## Frontend Context
Use these rules when editing HTML, CSS, or inline frontend markup/styles in Python:

- Read and apply `.github/instructions/frontend-ui-guidelines.instructions.md` before frontend style edits.
- Blue is the default primary button theme.
- Primary buttons must use tokenized CSS variables (not repeated hardcoded colors).
- Keep primary button border pink (`#ec4899`) via token usage.
- Ensure full primary button state coverage:
  - default
  - hover
  - active
  - focus-visible
  - disabled
- Keep focus-visible styles accessible and clearly visible.
- Frontend class names must match `^shek-[a-z0-9-]+$`.
- If a request conflicts with these rules, keep these rules and call out the conflict.

### Required Primary Button Tokens
- `--btn-primary: #2563eb`
- `--btn-hover: #1d4ed8`
- `--btn-active: #1e40af`
- `--btn-border: #ec4899`
- `--btn-focus: #93c5fd`
- `--btn-disabled: #93c5fd`
- `--btn-text: #ffffff`

## Backend Context (Python/FastAPI)
Use these rules when editing Python API code:

- Follow modern Python style compatible with `requires-python` in `pyproject.toml`.
- Use clear type hints for arguments and return values.
- Keep functions focused and small; extract reusable logic as needed.
- Keep imports clean; use formatter/linting expectations (ruff/format tools).
- Raise explicit exceptions and avoid silent error swallowing.
- Never hardcode secrets; use environment variables.

### FastAPI Rules
- Keep endpoints minimal and explicit.
- Use `async def` for I/O-bound handlers.
- Use Pydantic models for non-trivial input/output validation.
- Return stable JSON shapes and correct HTTP status codes.
- Use `Depends` for shared dependencies.
- Maintain a lightweight `/health` endpoint.
- Use lifespan events for startup/shutdown logic when needed.

## Security Context
Use these rules when creating or editing any route whose path starts with `/secure-`:

- Read and apply `.github/instructions/jwt-secure-routes.instructions.md` before adding or modifying `/secure-*` routes.
- All `/secure-*` routes are private and MUST be protected by a JWT precheck dependency (`Depends(require_jwt)`).
- JWT token must be supplied via the `Authorization: Bearer <token>` header.
- Missing, invalid, or expired tokens must return HTTP 401 with `{"detail": "ERROR: user unauthorized"}`.
- JWT secret must be loaded from the `JWT_SECRET_KEY` environment variable — never hardcoded.

## API Design Expectations
- Version intentionally for behavior changes.
- Use clear endpoint names.
- Keep semantics idempotent where appropriate (`GET`, `PUT`, `DELETE`).
- Provide useful error details without leaking internals.

## Testing Expectations
- Update/add tests for endpoint behavior changes.
- Use `fastapi.testclient.TestClient`.
- Assert both status code and body.
- Keep tests deterministic and isolated from external networks.

## Tooling and Workflow
- Dependency workflow is based on `uv`:
  - `uv sync --dev`
  - `uv run <command>`
  - `uv add`, `uv add --dev`, `uv remove`
- Keep `uv.lock` updated when dependency changes are made.

## Docker and CI
- Keep Docker images minimal and production-safe.
- CI should run dependency sync, tests, package build, and container build.
- Fail fast on test/build failures.
