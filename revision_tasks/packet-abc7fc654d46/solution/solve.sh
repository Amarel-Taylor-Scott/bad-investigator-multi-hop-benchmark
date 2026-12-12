#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K323", "action": "request", "evidence": ["S556", "S616", "S904"]}
RECORD
