#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "reconcile", "via": "K495", "evidence": ["S315", "S673", "S896"]}
RECORD
