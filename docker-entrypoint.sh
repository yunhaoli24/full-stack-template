export NITRO_SSL_CERT="`cat /workspace/frontend/.output/public/server.crt`"
export NITRO_SSL_KEY="`cat /workspace/frontend/.output/public/server.key`"
(node /workspace/frontend/.output/server/index.mjs & /workspace/backend/.venv/bin/fastapi run /workspace/backend/app/main.py --port 8080 --host 0.0.0.0)
