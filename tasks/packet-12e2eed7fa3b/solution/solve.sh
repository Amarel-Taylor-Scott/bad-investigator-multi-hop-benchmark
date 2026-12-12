#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "reconcile", "via": "K514", "evidence": ["S274", "S467", "S774"]}
RECORD
