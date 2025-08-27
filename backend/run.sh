#!/usr/bin/env bash
set -euo pipefail
export PYTHONUNBUFFERED=1
export HOST=${HOST:-0.0.0.0}
export PORT=${PORT:-12000}
export DATA_DIR=${DATA_DIR:-$(dirname "$0")/app/data}
# Ensure backend is importable as a package
export PYTHONPATH="$(pwd):$PYTHONPATH"
uvicorn backend.app.main:app --host $HOST --port $PORT --reload --proxy-headers --forwarded-allow-ips='*'
