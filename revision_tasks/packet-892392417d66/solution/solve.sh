#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K920", "action": "flag", "evidence": ["S196", "S587", "S846"]}
RECORD
