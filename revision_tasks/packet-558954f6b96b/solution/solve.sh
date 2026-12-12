#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K438", "action": "reconcile", "evidence": ["S188", "S267", "S494"]}
RECORD
