#!/usr/bin/env bash
set -e
cd "$(dirname "$0")/.."
MSYS_NO_PATHCONV=1 docker compose exec -T spark-master python data/download.py
