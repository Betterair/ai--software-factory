#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <user@host> <remote_path> [branch]"
  exit 1
fi

TARGET="$1"
REMOTE_PATH="$2"
BRANCH="${3:-main}"

ssh "$TARGET" "mkdir -p $REMOTE_PATH"
rsync -az --delete \
  --exclude '.git' \
  --exclude '.env' \
  --exclude 'node_modules' \
  --exclude '.next' \
  ./ "$TARGET:$REMOTE_PATH/"

ssh "$TARGET" "cd $REMOTE_PATH && \
  cp -n .env.example .env && \
  docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build && \
  docker compose ps"
