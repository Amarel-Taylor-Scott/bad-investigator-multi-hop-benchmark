#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K915", "action": "reconcile", "evidence": ["S502", "S708", "S710"]}
RECORD
