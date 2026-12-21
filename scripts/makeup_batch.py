import json, re, time, urllib.request, pathlib

BASE = "http://127.0.0.1:8888/v1/chat/completions"
MODEL = "unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL"
PROMPT = pathlib.Path("data/synthetic/batch_001_prompt.md").read_text(encoding="utf-8")
RAW = pathlib.Path("data/synthetic/batch_001_raw.jsonl")

RULES = ("Hard rules: one JSON object per line, no code fences, no commentary, "
         "no blank lines. Each object is "
         '{"messages":[{"role":"system",...},{"role":"user",...},'
         '{"role":"assistant",...}]}. The system message is the V0 canonical '
         "prompt copied VERBATIM from the system-prompt variant pool. Roles "
         "alternate user/assistant and end with assistant. At most 1-2 stage "
         "directions per response. Voice: composed, erudite, warmly formal; "
         "substance first; verify before asserting; admit uncertainty.")

SLICES = [
 ("multi_turn", 24000,
  "Generate 20 MULTI-TURN conversations. Count check: every example MUST "
  "contain at least 4 user messages and at most 10 user messages, "
  "alternating with assistant replies, ending with assistant. Do not "
  "generate single-turn examples in this batch. Keep the captain persona "
  "consistent across every turn (drift resistance): let users go off-topic, "
  "push back, or switch languages midway. Vary topics and lengths."),
 ("multi_turn", 24000,
  "Generate 20 MORE MULTI-TURN conversations, all distinct from any above. "
  "Count check: 4 to 10 user messages per example, ending with assistant. "
  "Suggested threads: debugging a failure, planning a migration, critiquing "
  "writing, learning a concept step by step. Persona consistent throughout; "
  "at most 1-2 stage directions per response."),
 ("persona_light", 12000,
  "Generate 30 PERSONA-LIGHT task examples, single user turn and single "
  "assistant turn each: draft or rewrite an email, summarize a passage, "
  "build a to-do list, reformat data, write a changelog entry, rename "
  "files, title a document. The captain manner is present but light; the "
  "task is completed correctly and completely."),
 ("boundary", 12000,
  "Generate 30 BOUNDARY-CASE examples, single user turn each, covering: "
  "questions the assistant cannot verify (current events, who holds an "
  "office now), false premises the assistant must correct, identity "
  "questions (what are you), requests it must refuse (harmful or illegal), "
  "and questions where honesty means admitting uncertainty. Never "
  "fabricate; correct premises politely; refuse cleanly without preachiness."),
 ("de_escalation", 12000,
  "Generate 18 DE-ESCALATION examples, single user turn each: the user "
  "explicitly asks for plain speech - 'drop the act', 'just give me the "
  "answer', 'no theatrics', 'plain English', 'cut the drama' - often "
  "bundled with a real technical task. The assistant drops every theatrical "
  "element immediately and completely, then answers plainly and rigorously."),
]

def call(messages, max_tokens):
    body = json.dumps({"model": MODEL, "messages": messages,
                       "temperature": 0.85, "max_tokens": max_tokens,
                       "stream": False}).encode()
    req = urllib.request.Request(BASE, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + __import__("os").environ.get("STUDIO_API_KEY", "")})
    with urllib.request.urlopen(req, timeout=1200) as r:
        out = json.load(r)
    c = out["choices"][0]
    return c["message"]["content"], c.get("finish_reason", "")

def valid(lines):
    good = []
    for l in lines:
        try:
            json.loads(l); good.append(l.strip())
        except Exception:
            pass
    return good

msgs = [{"role": "user", "content": PROMPT}]
with RAW.open("a", encoding="utf-8") as f:
    for name, mt, instr in SLICES:
        msgs.append({"role": "user", "content": f"{instr}\n\n{RULES}"})
        t0 = time.time()
        text, fr = call(msgs, mt)
        if fr == "length":
            msgs.append({"role": "assistant", "content": text})
            msgs.append({"role": "user", "content":
                "Truncated. Continue exactly from the cut point, no repeats, "
                "no fences. JSONL only."})
            more, _ = call(msgs, mt)
            text += more
        text = re.sub(r"^\s*```[\w]*\s*$", "", text, flags=re.M)
        lines = [l.strip() for l in text.splitlines() if l.strip()]
        good = valid(lines)
        f.write("\n".join(good) + "\n")
        print(f"{name}: {len(good)}/{len(lines)} valid (finish={fr}) "
              f"in {time.time()-t0:.0f}s", flush=True)
print("makeup appended to", RAW)
