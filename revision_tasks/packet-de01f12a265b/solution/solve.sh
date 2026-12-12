#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K671", "action": "flag", "evidence": ["S306", "S313", "S359"]}
RECORD
