#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K915", "action": "request", "evidence": ["S365", "S633", "S710"]}
RECORD
