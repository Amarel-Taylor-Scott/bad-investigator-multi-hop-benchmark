#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "flag", "via": "K283", "evidence": ["S256", "S620"]}
RECORD
