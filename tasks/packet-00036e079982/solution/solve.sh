#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "reconcile", "via": "K643", "evidence": ["S161", "S394", "S706"]}
RECORD
