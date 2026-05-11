---
description: "Use when creating, editing, or reviewing any route whose path starts with /secure-. Enforces JWT precheck via FastAPI Depends, proper 401 responses, and environment-based secret management."
name: "JWT Secure Routes"
applyTo: "**/*.py"
---
# JWT Secure Routes

## Scope

These rules apply to **every FastAPI route whose path starts with `/secure-`**.  
All such routes are private and MUST NOT be accessible without a valid JWT token.

---

## JWT Header Contract

- The JWT MUST be supplied by the caller in the `Authorization` HTTP request header.
- The expected format is: `Authorization: Bearer <token>`
- Any request missing the header, or supplying a malformed / expired token, MUST be rejected.

---

## Required: JWT Precheck Dependency

- MUST implement a reusable FastAPI dependency (e.g. `require_jwt`) that:
  1. Reads the `Authorization` header via `fastapi.Header`.
  2. Validates the `Bearer ` prefix; rejects anything else.
  3. Decodes and verifies the JWT signature using the secret loaded from the environment variable `JWT_SECRET_KEY`.
  4. Raises `fastapi.HTTPException(status_code=401, detail="ERROR: user unauthorized")` for **any** of the following:
     - Header absent or empty.
     - Token does not start with `Bearer `.
     - Token signature invalid.
     - Token expired (`exp` claim past).
     - Token malformed / cannot be decoded.
- MUST use `PyJWT` (`import jwt`) or `python-jose` for decoding; do NOT implement manual JWT parsing.
- MUST NOT catch broad `Exception`; catch specific JWT exceptions (`jwt.ExpiredSignatureError`, `jwt.InvalidTokenError`, or equivalents from `python-jose`).

### Minimal reference shape

```python
from fastapi import Depends, Header, HTTPException, status
import jwt  # PyJWT
import os

def require_jwt(authorization: str = Header(...)) -> dict:
    if not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="ERROR: user unauthorized",
        )
    token = authorization.removeprefix("Bearer ")
    secret = os.environ["JWT_SECRET_KEY"]
    try:
        payload = jwt.decode(token, secret, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="ERROR: user unauthorized",
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="ERROR: user unauthorized",
        )
    return payload
```

---

## Route Registration Rules

- Every route whose path starts with `/secure-` MUST declare `Depends(require_jwt)` either:
  - As a parameter: `async def handler(..., _: dict = Depends(require_jwt))`, or
  - Via an `APIRouter` with `dependencies=[Depends(require_jwt)]` applied at router level.
- MUST NOT protect `/secure-*` routes via middleware alone — the `Depends` precheck is mandatory so FastAPI generates correct 401 OpenAPI docs.
- MUST NOT bypass `require_jwt` for any `/secure-*` route, including test-only or debug variants.

---

## Secret Management

- JWT secret MUST be read from the environment variable `JWT_SECRET_KEY`.
- MUST NOT hardcode the secret or a fallback value in source code.
- MUST raise a clear startup error (e.g. `KeyError`) if `JWT_SECRET_KEY` is unset, rather than silently defaulting to an empty string.
- Include `JWT_SECRET_KEY` as a required variable in `.env.example` or project documentation.

---

## Error Response Contract

- All rejection responses from `require_jwt` MUST use:
  - HTTP status code: `401`
  - Body: `{"detail": "ERROR: user unauthorized"}`
- MUST NOT expose token internals, signature details, or stack traces in the response body.

---

## Testing Requirements

- Add a test module (e.g. `tests/test_secure_routes.py`) for every `/secure-*` endpoint covering:
  - `401` when `Authorization` header is absent.
  - `401` when token is invalid or expired.
  - `200` (or expected status) when a valid signed token is provided.
- Use `fastapi.testclient.TestClient`.
- Generate test tokens with the same `JWT_SECRET_KEY` set in the test environment; never use real production secrets in tests.

---

## Dependency Installation

- Add `PyJWT` (or `python-jose[cryptography]`) via `uv add PyJWT`.
- Keep `uv.lock` updated after adding the dependency.
