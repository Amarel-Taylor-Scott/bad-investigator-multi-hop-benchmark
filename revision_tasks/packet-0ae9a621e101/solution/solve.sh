#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K847", "action": "request", "evidence": ["S242", "S315", "S526"]}
RECORD
