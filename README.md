# Full-Stack (FastAPI + Nuxt)

A full-stack template that runs locally and in containers: FastAPI for the backend and Nuxt for the frontend, providing a consistent experience for development, testing, building, and deployment. Optional CUDA support, with a Docker multi-stage build and a unified entrypoint script included.

## Feature Overview
- Backend: FastAPI app (routes in `backend/app/routers/`, settings in `backend/app/core/`)
- Frontend: Nuxt app (source in `frontend/app/`, static assets in `frontend/public/`)
- Scripts & conventions: unified commands for install, dev, test, format, and lint
- Docker: multi-stage build for frontend, CUDA runtime for backend, unified `docker-entrypoint.sh`
- Testing: backend Pytest with coverage ≥ 90%; frontend Vitest (unit/nuxt/e2e)

---

## Directory Structure
```
backend/                # FastAPI app
  app/
    routers/            # API routes (organized by prefix, e.g., ping, websocket)
    core/               # Settings/init (includes CORS config)
  scripts/              # Dev/Test/Lint scripts
  tests/                # Pytest (test_*.py)
frontend/               # Nuxt app
  app/                  # Source root
  test/                 # Vitest: unit/nuxt/e2e
  public/               # Static assets
.dockerignore
docker-entrypoint.sh    # Docker runtime entry (Node:3000, FastAPI:8080)
Dockerfile              # Multi-stage build (frontend) and CUDA runtime (backend)
README.md               # This documentation
```

---

## Prerequisites
- Node.js ≥ 18; `pnpm` recommended
- Python ≥ 3.11; `uv` recommended (replacement for pip + venv)
- Docker (optional, for containerized run/deploy)
- NVIDIA CUDA (optional, if GPU is needed)

---

## Quick Start (Local)

### 1) Install Dependencies
- Backend (in `backend/`)
  ```bash
  uv sync --dev
  ```
- Frontend (in `frontend/`)
  ```bash
  pnpm install
  ```

### 2) Configure Environment Variables
- Backend: `backend/.env`
  ```env
  DEVICE=cpu          # cpu | cuda (default cpu)
  # Tighten CORS in production
  # e.g.: CORS_ORIGINS=http://localhost:3000
  ```
- Frontend: `frontend/.env`
  ```env
  # Local FastAPI default port is 8000
  BASE_URL=http://127.0.0.1:8000
  ```

Tip: In containers, the backend listens on port 8080; set `BASE_URL` to `http://127.0.0.1:8080` for the frontend accordingly.

### 3) Start Development Mode
- Backend (hot reload) in `backend/`:
  ```bash
  bash backend/scripts/dev.sh
  # or
  uv run fastapi dev
  ```
  Default: `http://127.0.0.1:8000`

- Frontend (hot reload) in `frontend/`:
  ```bash
  pnpm dev
  ```
  Default: `http://127.0.0.1:3000`

---

## Testing & Quality

### Backend (Pytest + Coverage ≥ 90%)
- Run tests (in `backend/`):
  ```bash
  bash backend/scripts/test.sh
  # or
  uv run pytest --cov --cov-fail-under=90
  ```
- Lint/Format:
  ```bash
  bash backend/scripts/lint.sh
  ```
- Reports: coverage XML/JUnit emitted (for CI)

### Frontend (Vitest)
- Run:
  ```bash
  pnpm test:run   # CLI
  # or
  pnpm test       # interactive/with UI (if configured)
  ```
- Lint:
  ```bash
  pnpm lint
  ```
- Build:
  ```bash
  pnpm build
  ```

---

## Docker Usage

### Build & Run
```bash
# Build
docker build -t full-stack .

# Run (map frontend port 3000)
docker run --rm -p 3000:3000 full-stack
```

- Inside the container, `docker-entrypoint.sh` launches both:
  - Node (frontend) on `3000`
  - FastAPI (backend) on `8080`
- To access the backend API from the host, set in the frontend:
  ```env
  # frontend/.env
  BASE_URL=http://127.0.0.1:8080
  ```

### GPU (Optional)
- The image includes a CUDA runtime; enable GPU with `--gpus all`, and set in backend:
  ```env
  # backend/.env
  DEVICE=cuda
  ```
- Refer to NVIDIA Docker docs for hardware/driver requirements.

---

## Configuration & Security
- Environment variables:
  - Backend: `backend/.env` (e.g., `DEVICE=cpu|cuda`)
  - Frontend: `frontend/.env` (e.g., `BASE_URL=http://127.0.0.1:8000` for dev, `8080` in containers)
- Do not commit sensitive information
- CORS: `*` is allowed by default only for development; tighten in production in `backend/app/core/` (e.g., specify allowed origins)
- Runtime: backend Docker image supports CUDA; defaults to CPU unless overridden via `DEVICE`

---

## Command Cheatsheet

- Backend install: `uv sync --dev` (directory: `backend/`)
- Backend dev: `bash backend/scripts/dev.sh` or `uv run fastapi dev`
- Backend tests: `bash backend/scripts/test.sh`
- Backend lint/format: `bash backend/scripts/lint.sh`
- Frontend install: `pnpm install` (directory: `frontend/`)
- Frontend dev: `pnpm dev`
- Frontend build: `pnpm build`
- Frontend lint: `pnpm lint`
- Frontend tests: `pnpm test:run` or `pnpm test`
- Docker: `docker build -t full-stack . && docker run -p 3000:3000 full-stack`

---

## Troubleshooting
- Frontend cannot reach backend: ensure `BASE_URL` in `frontend/.env` points to the correct port
  - Local dev: `http://127.0.0.1:8000`
  - Container/bundled: `http://127.0.0.1:8080`
- CORS errors: tighten CORS origins in production; `*` is acceptable for development
- CUDA not working: run container with `--gpus all` and set `DEVICE=cuda`
- Port conflicts: local frontend `3000`, backend `8000`; container backend `8080`

