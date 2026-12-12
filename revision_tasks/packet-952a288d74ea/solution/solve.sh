#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K323", "action": "request", "evidence": ["S616", "S623", "S798"]}
RECORD
