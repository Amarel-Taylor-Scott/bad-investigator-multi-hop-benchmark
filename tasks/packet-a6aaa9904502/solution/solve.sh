#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "request", "via": "K708", "evidence": ["S119", "S500"]}
RECORD
