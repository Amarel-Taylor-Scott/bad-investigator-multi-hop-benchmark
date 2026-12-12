#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "flag", "via": "K230", "evidence": ["S229", "S812"]}
RECORD
