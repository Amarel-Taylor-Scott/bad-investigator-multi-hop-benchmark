#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "clear", "via": "K210", "evidence": ["S518", "S578"]}
RECORD
