#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K622", "action": "clear", "evidence": ["S278", "S351", "S659"]}
RECORD
