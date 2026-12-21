"""Validate persona JSONL: schema, role order, stage-direction budget."""
import json, re, sys, pathlib

STAGE_MAX = 2
path = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path("data/golden/anchors.jsonl")
errors = 0
for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
    if not line.strip():
        continue
    try:
        obj = json.loads(line)
        msgs = obj["messages"]
        assert msgs[0]["role"] == "system" and msgs[-1]["role"] == "assistant"
        assert all(m["role"] in ("system", "user", "assistant") for m in msgs)
        reply = msgs[-1]["content"]
        stage = len(re.findall(r"\*[^*]+\*", reply))
        if stage > STAGE_MAX:
            print(f"line {n}: {stage} stage directions (max {STAGE_MAX})"); errors += 1
    except Exception as e:
        print(f"line {n}: {e}"); errors += 1
print(f"{path}: {'FAIL' if errors else 'OK'} ({errors} errors)")
sys.exit(1 if errors else 0)
