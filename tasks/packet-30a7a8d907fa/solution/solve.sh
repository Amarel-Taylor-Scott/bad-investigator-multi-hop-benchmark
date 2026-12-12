#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "request", "via": "K466", "evidence": ["S118", "S905"]}
RECORD
