#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K854", "action": "reconcile", "evidence": ["S491", "S632", "S853"]}
RECORD
