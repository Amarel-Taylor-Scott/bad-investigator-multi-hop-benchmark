#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "clear", "via": "K720", "evidence": ["S504", "S640"]}
RECORD
