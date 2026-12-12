#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "request", "via": "K329", "evidence": ["S233", "S473"]}
RECORD
