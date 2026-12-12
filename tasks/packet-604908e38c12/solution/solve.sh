#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "flag", "via": "K961", "evidence": ["S442", "S444"]}
RECORD
