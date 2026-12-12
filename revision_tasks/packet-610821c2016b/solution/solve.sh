#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K438", "action": "clear", "evidence": ["S481", "S482", "S494"]}
RECORD
