#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "clear", "via": "K899", "evidence": ["S121", "S211"]}
RECORD
