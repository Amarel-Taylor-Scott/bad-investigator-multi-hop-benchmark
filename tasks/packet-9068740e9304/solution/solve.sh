#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"action": "flag", "via": "K194", "evidence": ["S132", "S940"]}
RECORD
