#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K933", "action": "request", "evidence": ["S332", "S370", "S776"]}
RECORD
