"""Generate isolated Harbor tasks with the same exact scorer as the offline replay."""
from pathlib import Path
from records import ROOT,build,grade,spec
import json,inspect,stat

def put(path,text,script=False):
    path.parent.mkdir(exist_ok=True,parents=True)
    path.write_text(text.strip()+'\n')
    if script:path.chmod(path.stat().st_mode|stat.S_IXUSR|stat.S_IXGRP|stat.S_IXOTH)

def compile_packets(out,items=None):
    cfg=spec['controls']
    for slug,d in (build() if items is None else items).items():
        directory=out/slug
        dst='/app/output/'+spec['output_file']
        put(directory/'task.toml',f'''schema_version = "1.0"
[task]
name = "teleionlabs/investigation__{slug}"
description = "Check a claim across original records."
authors = [{{ name = "Taylor Amarel", email = "taylor@teleionlabs.com" }}]
keywords = ["verification", "investigation"]
[metadata]
difficulty = "easy"
category = "document-review"
[verifier]
timeout_sec = {cfg['timeout']}.0
environment_mode = "separate"
network_mode = "no-network"
[agent]
timeout_sec = {cfg['agent_timeout']}.0
[environment]
build_timeout_sec = {cfg['agent_timeout']}.0
cpus = {cfg['cpus']}
memory_mb = {cfg['memory']}
network_mode = "no-network"
allow_internet = false''')
        put(directory/'instruction.md',d['prompt']+f"\n\nRead the records in /app/workspace. Write the object to {dst}.")
        put(directory/'environment/Dockerfile','''FROM python:3.12-slim
WORKDIR /app
RUN mkdir -p /app/workspace /app/output
COPY workspace/ /app/workspace/
RUN chmod -R a-w /app/workspace
RUN chown 65534:65534 /app/output
USER 65534:65534''')
        for name,body in d['files'].items():put(directory/'environment/workspace'/name,body)
        put(directory/'solution/solve.sh',f"""#!/bin/sh
set -eu
mkdir -p /app/output
cat <<'RECORD' > {dst}
{json.dumps(d['key'])}
RECORD""",True)
        put(directory/'tests/test.sh',"""#!/bin/sh
set -eu
mkdir -p /logs/verifier
python3 /tests/test_outputs.py""",True)
        put(directory/'tests/test_outputs.py',f'''from pathlib import Path
import json

{inspect.getsource(grade)}
if __name__ == "__main__":
    try:
        raw=Path("{dst}").read_text()
    except (OSError,UnicodeError):
        raw=""
    checks=grade(raw,{d['key']!r})
    reward=int(checks["passed"])
    Path("/logs/verifier/rewards.json").write_text(json.dumps(dict(reward=reward,checks=checks)))
    Path("/logs/verifier/reward.txt").write_text(str(reward))
''')

if __name__=='__main__':compile_packets(ROOT/'tasks')
