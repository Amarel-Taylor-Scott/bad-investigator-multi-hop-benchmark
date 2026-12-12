#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K664", "action": "reconcile", "evidence": ["S383", "S759", "S890"]}
RECORD
