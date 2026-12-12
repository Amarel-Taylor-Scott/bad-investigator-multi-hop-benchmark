#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K588", "action": "clear", "evidence": ["S266", "S583", "S783"]}
RECORD
