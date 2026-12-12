#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K588", "action": "clear", "evidence": ["S357", "S783", "S837"]}
RECORD
