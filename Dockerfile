FROM node:22-alpine as build-stage

WORKDIR /workspace/frontend/
RUN npm install -g pnpm --registry=https://registry.npmmirror.com

COPY frontend/.npmrc frontend/package.json frontend/pnpm-lock.yaml ./
RUN pnpm install --frozen-lockfile --registry=https://registry.npmmirror.com

COPY frontend/. .
RUN pnpm build

FROM nvidia/cuda:12.6.3-cudnn-devel-ubuntu22.04

RUN apt update && apt install -y curl ffmpeg libsm6 libxext6 && apt clean

# Install Node.js (v22) and expose `node` in PATH
RUN curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.1/install.sh | bash \
    && export NVM_DIR="$HOME/.nvm" \
    && [ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh" \
    && nvm install 22 \
    && nvm alias default 22 \
    && ln -s "$(bash -lc 'export NVM_DIR="$HOME/.nvm"; . "$NVM_DIR/nvm.sh"; command -v node')" /usr/local/bin/node

WORKDIR /workspace/backend/

COPY --from=ghcr.io/astral-sh/uv:0.8.13 /uv /uvx /bin/

RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,source=backend/uv.lock,target=uv.lock \
    --mount=type=bind,source=backend/pyproject.toml,target=pyproject.toml \
    uv sync --locked --no-install-project

ADD backend /workspace/backend/

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked

COPY --from=build-stage /workspace/frontend/.output /workspace/frontend/.output

COPY docker-entrypoint.sh /workspace/docker-entrypoint.sh

WORKDIR /workspace
ENTRYPOINT [ "bash", "docker-entrypoint.sh" ]
