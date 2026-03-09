#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${1:-http://localhost}"

echo "Checking nginx: $BASE_URL/healthz"
curl -fsS "$BASE_URL/healthz"

echo "Checking api health: $BASE_URL/api/health"
curl -fsS "$BASE_URL/api/health"

echo "Checking api ready: $BASE_URL/api/ready"
curl -fsS "$BASE_URL/api/ready"

echo "Checking api version: $BASE_URL/api/version"
curl -fsS "$BASE_URL/api/version"

echo "Health checks passed."
