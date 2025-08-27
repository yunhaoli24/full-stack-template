export NITRO_SSL_CERT="`cat /workspace/frontend/.output/public/server.crt`"
export NITRO_SSL_KEY="`cat /workspace/frontend/.output/public/server.key`"
# Proxy backend through frontend (Nuxt) inside container; do not expose backend port
export BASE_URL="http://127.0.0.1:8080"
(node /workspace/frontend/.output/server/index.mjs & /workspace/backend/.venv/bin/fastapi run /workspace/backend/app/main.py --port 8080 --host 0.0.0.0)
