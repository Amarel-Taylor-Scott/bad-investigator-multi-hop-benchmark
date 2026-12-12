#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "request", "via": "K308", "evidence": ["S138", "S256"]}
RECORD
