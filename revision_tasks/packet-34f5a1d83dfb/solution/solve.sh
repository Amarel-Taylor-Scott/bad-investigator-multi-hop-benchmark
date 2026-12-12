#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K824", "action": "request", "evidence": ["S650", "S903", "S913"]}
RECORD
