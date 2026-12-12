#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > /app/output/answer.json
{"via": "K933", "action": "flag", "evidence": ["S370", "S427", "S600"]}
RECORD
