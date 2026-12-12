#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K631", "action": "flag", "evidence": ["S275", "S403", "S429"]}
RECORD
