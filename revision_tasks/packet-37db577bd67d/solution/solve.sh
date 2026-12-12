#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K671", "action": "request", "evidence": ["S265", "S359", "S673"]}
RECORD
