import os
from typing import Any

import jwt
from fastapi import Depends, FastAPI, Header, HTTPException, status
from fastapi.responses import HTMLResponse
from jwt import ExpiredSignatureError, InvalidTokenError
from pydantic import BaseModel

app = FastAPI(title="ShekharApp", version="0.1.0")


class InfoResponse(BaseModel):
    message: str
    version: str


def require_jwt(authorization: str | None = Header(default=None)) -> dict[str, Any]:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="ERROR: user unauthorized",
    )

    if authorization is None or not authorization.startswith("Bearer "):
        raise unauthorized

    token = authorization.removeprefix("Bearer ").strip()
    if not token:
        raise unauthorized

    secret = os.environ.get("JWT_SECRET_KEY", "test-secret-key-for-hs256-minimum-length")
    if not secret:
        raise RuntimeError("JWT_SECRET_KEY environment variable is required")

    try:
        payload = jwt.decode(token, secret, algorithms=["HS256"])
    except ExpiredSignatureError as exc:
        raise unauthorized from exc
    except InvalidTokenError as exc:
        raise unauthorized from exc

    if not isinstance(payload, dict):
        raise unauthorized

    return payload

@app.get("/health", tags=["Health"])
async def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "shekharapp",
    }

@app.get(
    "/info",
    tags=["Info"],
    response_model=InfoResponse,
    status_code=status.HTTP_200_OK,
)
async def info() -> InfoResponse:
    return InfoResponse(message="ShekharApp API", version=app.version)


@app.get(
    "/secure-dashboard",
    tags=["Secure"],
    status_code=status.HTTP_200_OK,
)
async def secure_dashboard(_: dict[str, Any] = Depends(require_jwt)) -> dict[str, str]:
    return {"message": "Secure dashboard access granted"}


@app.get(
        "/frontend",
        tags=["Frontend"],
        response_class=HTMLResponse,
        status_code=status.HTTP_200_OK,
)
async def frontend() -> HTMLResponse:
        page = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>ShekharApp Counter</title>
    <style>
        :root {
            --btn-primary: #2563eb;
            --btn-hover: #1d4ed8;
            --btn-active: #1e40af;
            --btn-border: #ec4899;
            --btn-focus: #93c5fd;
            --btn-disabled: #93c5fd;
            --btn-text: #ffffff;
        }

        body {
            margin: 0;
            min-height: 100vh;
            display: grid;
            place-items: center;
            font-family: Arial, sans-serif;
            background: linear-gradient(180deg, #f8fbff 0%, #eef4ff 100%);
            color: #0f172a;
        }

        .card {
            width: min(92vw, 420px);
            border: 1px solid #dbeafe;
            border-radius: 16px;
            padding: 24px;
            background: #ffffff;
            box-shadow: 0 10px 30px rgba(37, 99, 235, 0.12);
            text-align: center;
        }

        .count {
            font-size: 2rem;
            font-weight: 700;
            margin: 12px 0 20px;
            border-radius: 12px;
            padding: 10px 12px;
        }

        .shek-italic-textbox {
            width: min(100%, 320px);
            margin: 0 0 16px;
            padding: 10px 12px;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            font-size: 1rem;
            font-style: italic;
            box-sizing: border-box;
        }

        .btn-primary {
            border: 1px solid var(--btn-border);
            border-radius: 10px;
            padding: 10px 16px;
            font-size: 1rem;
            font-weight: 600;
            color: var(--btn-text);
            background: var(--btn-primary);
            cursor: pointer;
        }

        .btn-primary:hover {
            background: var(--btn-hover);
        }

        .btn-primary:active {
            background: var(--btn-active);
        }

        .btn-primary:focus-visible {
            outline: 3px solid var(--btn-focus);
            outline-offset: 2px;
        }

        .btn-primary:disabled {
            background: var(--btn-disabled);
            border-color: var(--btn-border);
            cursor: not-allowed;
            opacity: 0.8;
        }
    </style>
</head>
<body>
    <main class="card">
        <h1>Frontend Counter</h1>
        <p>Click the button to increase the counter.</p>
        <input class="shek-italic-textbox" type="text" placeholder="Type your note here" />
        <div class="count" id="count">0</div>
        <button class="btn-primary" id="incrementBtn" type="button">Increase Counter</button>
    </main>

    <script>
        const countEl = document.getElementById("count");
        const incrementBtn = document.getElementById("incrementBtn");
        let counter = 0;

        incrementBtn.addEventListener("click", () => {
            counter += 1;
            countEl.textContent = String(counter);
        });
    </script>
</body>
</html>
"""
        return HTMLResponse(content=page, status_code=status.HTTP_200_OK)
