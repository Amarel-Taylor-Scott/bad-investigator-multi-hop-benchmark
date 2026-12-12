#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K891", "action": "flag", "evidence": ["S184", "S205", "S663"]}
RECORD
