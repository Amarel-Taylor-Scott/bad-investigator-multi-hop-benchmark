#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K920", "action": "flag", "evidence": ["S188", "S587", "S956"]}
RECORD
