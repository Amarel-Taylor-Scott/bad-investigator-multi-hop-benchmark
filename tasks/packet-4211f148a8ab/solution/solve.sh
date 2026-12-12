#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "reconcile", "via": "K456", "evidence": ["S428", "S494", "S812"]}
RECORD
