#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "reconcile", "via": "K239", "evidence": ["S139", "S140", "S673"]}
RECORD
