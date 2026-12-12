#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K622", "action": "clear", "evidence": ["S608", "S642", "S659"]}
RECORD
