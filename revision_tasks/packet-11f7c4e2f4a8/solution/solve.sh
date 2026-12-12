#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K803", "action": "flag", "evidence": ["S137", "S775", "S902"]}
RECORD
