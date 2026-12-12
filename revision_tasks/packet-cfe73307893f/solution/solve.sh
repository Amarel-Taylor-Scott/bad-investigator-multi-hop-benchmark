#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K891", "action": "clear", "evidence": ["S160", "S205", "S758"]}
RECORD
