#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "clear", "via": "K664", "evidence": ["S844", "S892"]}
RECORD
