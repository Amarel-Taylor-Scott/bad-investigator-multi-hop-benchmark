#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K684", "action": "reconcile", "evidence": ["S675", "S807", "S836"]}
RECORD
