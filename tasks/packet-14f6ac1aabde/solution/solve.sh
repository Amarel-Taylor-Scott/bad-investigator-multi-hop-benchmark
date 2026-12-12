#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "flag", "via": "K443", "evidence": ["S557", "S826"]}
RECORD
