#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K664", "action": "reconcile", "evidence": ["S498", "S618", "S890"]}
RECORD
