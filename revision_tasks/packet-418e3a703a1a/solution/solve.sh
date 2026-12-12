#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K824", "action": "request", "evidence": ["S205", "S650", "S952"]}
RECORD
