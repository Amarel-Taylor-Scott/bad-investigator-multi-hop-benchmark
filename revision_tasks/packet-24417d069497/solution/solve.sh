#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K803", "action": "clear", "evidence": ["S137", "S455", "S601"]}
RECORD
