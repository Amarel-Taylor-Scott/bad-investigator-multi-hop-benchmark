#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "reconcile", "via": "K131", "evidence": ["S395", "S457", "S582"]}
RECORD
