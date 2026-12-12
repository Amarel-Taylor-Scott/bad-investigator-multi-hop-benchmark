#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "request", "via": "K125", "evidence": ["S152", "S860"]}
RECORD
