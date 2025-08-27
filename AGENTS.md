# Repository Guidelines

## Project Structure & Module Organization
- backend/: FastAPI app in `app/` (routers in `app/routers/`, settings in `app/core/`), tests in `tests/`.
- frontend/: Nuxt app in `app/`, tests in `test/` (`unit/`, `e2e/`, `nuxt/`), static in `public/`.
- Docker: Multi-stage build for frontend, CUDA-enabled runtime for backend. Entrypoint `docker-entrypoint.sh` runs Node (frontend) on 3000 and FastAPI on 8080.

## Build, Test, and Development Commands
- Backend install: `uv sync --dev` (run in `backend/`).
- Backend dev: `bash backend/scripts/dev.sh` or `uv run fastapi dev`.
- Backend test: `bash backend/scripts/test.sh` (coverage XML/JUnit emitted; 90% threshold).
- Backend lint/format: `bash backend/scripts/lint.sh`.
- Frontend install: `pnpm install` (run in `frontend/`).
- Frontend dev: `pnpm dev`; build: `pnpm build`; lint: `pnpm lint`; tests: `pnpm test:run` or `pnpm test`.
- Docker: `docker build -t full-stack .` then `docker run -p 3000:3000 full-stack`.

## Coding Style & Naming Conventions
- Python: Ruff formatter; 4-space indent; snake_case for modules/functions, PascalCase for classes; add type hints.
- Vue/TS: ESLint (antfu + Nuxt); 2-space indent; PascalCase components; colocate styles in `app/assets`; prefer composables and store via Pinia.
- Naming: tests mirror module names; endpoints under `backend/app/routers/` with clear prefixes (e.g., `ping`, `websocket`).

## Testing Guidelines
- Backend: Pytest in `backend/tests/` with files `test_*.py`; coverage enforced at 90% (`--cov-fail-under=90`). Example: `uv run pytest`.
- Frontend: Vitest projects for unit/Nuxt. Place tests in `frontend/test/{unit,e2e,nuxt}/*.{test,spec}.ts`. Example: `pnpm test` or `pnpm test:ui`.

## Commit & Pull Request Guidelines
- Commits: Prefer Conventional Commits, e.g., `feat(api): add /ping/version` or `build(docker): update base image`.
- PRs: include description, linked issues, UI screenshots (when applicable), and test evidence. Ensure `pnpm lint`, `pnpm build`, and `uv run pytest` pass locally.

## Security & Configuration Tips
- Env files: `backend/.env` (e.g., `DEVICE=cpu|cuda`), `frontend/.env` (e.g., `BASE_URL=http://127.0.0.1:8000`). Do not commit secrets.
- CORS: default allows `*`; restrict for production in `backend/app/core/settings.py`.
- Runtime: Docker image includes CUDA; backend defaults to CPU unless overridden via env.

