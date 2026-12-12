#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K847", "action": "reconcile", "evidence": ["S504", "S526", "S594"]}
RECORD
