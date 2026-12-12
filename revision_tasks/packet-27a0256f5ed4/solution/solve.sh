#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K854", "action": "reconcile", "evidence": ["S305", "S602", "S632"]}
RECORD
