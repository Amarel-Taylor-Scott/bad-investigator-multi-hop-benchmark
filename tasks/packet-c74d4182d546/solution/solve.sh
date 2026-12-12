#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "clear", "via": "K772", "evidence": ["S207", "S253"]}
RECORD
