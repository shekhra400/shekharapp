---
description: "Use when writing Python APIs, FastAPI routes, models, tests, Docker, or CI for this project. Enforces concise Python and FastAPI best practices with uv workflows."
name: "Python and FastAPI Best Practices"
applyTo: "**/*.py"
---
# Python and FastAPI Best Practices

- Target modern Python and keep code compatible with project `requires-python`.
- Prefer clear type hints everywhere (function args, returns, complex variables).
- Keep functions small and single-purpose; extract reusable logic into helpers/services.
- Use `ruff`/formatters and keep imports clean and deterministic.
- Raise explicit exceptions; never swallow errors silently.
- Keep secrets in environment variables, never hardcode credentials.

## FastAPI

- Keep API surface minimal and explicit; define only required endpoints.
- Use `async def` for I/O-bound endpoints.
- Validate inputs and outputs with Pydantic models for non-trivial payloads.
- Return stable JSON response shapes and proper HTTP status codes.
- Use dependency injection (`Depends`) for shared resources.
- Add lightweight health endpoint checks (`/health`) for runtime liveness.
- Keep startup/shutdown logic in lifespan events when needed.

## API Design

- Version intentionally and document behavior changes.
- Use clear endpoint names and avoid ambiguous verbs.
- Prefer idempotent operations for `GET`, `PUT`, and `DELETE` semantics.
- Include useful error details without leaking internals.

## Testing

- Add/update tests for every endpoint change.
- Use `fastapi.testclient.TestClient` for API tests.
- Assert both status code and response body.
- Keep tests deterministic and isolated from external networks by default.

## uv Workflow

- Use `uv sync --dev` to install dependencies.
- Use `uv run <command>` for app, tests, and tooling.
- Manage dependencies with `uv add`, `uv add --dev`, and `uv remove`.
- Keep lockfile current (`uv.lock`) after dependency changes.

## Docker and CI

- Keep Docker images minimal and production-safe.
- Build and test in CI on every pull request.
- Ensure CI runs dependency sync, tests, package build, and container build.
- Fail fast in CI when tests or build steps fail.
