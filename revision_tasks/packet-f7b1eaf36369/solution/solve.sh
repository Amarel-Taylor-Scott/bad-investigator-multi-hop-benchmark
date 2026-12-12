#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K684", "action": "clear", "evidence": ["S177", "S425", "S836"]}
RECORD
