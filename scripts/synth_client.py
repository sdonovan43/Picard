import json, os, re, sys, time, pathlib, urllib.request

BASE = "http://127.0.0.1:8888/v1/chat/completions"
MODEL = "unsloth/Qwen4-35B-A3B-GGUF:UD-Q4_K_XL"

def call(msgs, mt=16000, temp=0.8):
    body = json.dumps({"model": MODEL, "messages": msgs, "temperature": temp,
                       "max_tokens": mt, "stream": False}).encode()
    req = urllib.request.Request(BASE, data=body, headers={
        "Content-Type": "application/json",
        "Authorization": "Bearer " + os.environ["STUDIO_API_KEY"]})
    with urllib.request.urlopen(req, timeout=900) as r:
        o = json.load(r)["choices"][0]
    return o["message"]["content"], o.get("finish_reason", "")

def good_lines(text):
    text = re.sub(r"^\s*```[\w]*\s*$", "", text, flags=re.M)
    out = []
    for l in text.splitlines():
        l = l.strip()
        try:
            json.loads(l); out.append(l)
        except Exception:
            pass
    return out

if not os.environ.get("STUDIO_API_KEY"):
    sys.exit("STUDIO_API_KEY not set - run: export STUDIO_API_KEY=sk-unsloth-...")

prompt = pathlib.Path("data/synthetic/batch_001_prompt.md").read_text(encoding="utf-8")

if sys.argv[1] == "canary":
    msgs = [{"role": "user", "content": prompt},
            {"role": "user", "content": "Test pass: 10 examples - 4 technical, 3 persona-light, 2 de-escalation, 1 refusal-boundary - per the hard output rules. JSONL only, no fences, no commentary."}]
    t = time.time()
    text, fr = call(msgs, mt=16000)
    g = good_lines(text)
    print(f"finish={fr} valid={len(g)}/10 in {time.time()-t:.0f}s")
    print("\n".join(g[:3]))
else:
    out = pathlib.Path("data/synthetic/batch_001_raw.jsonl")
    total = 0
    for n in range(1, 5):
        convo = [{"role": "user", "content": prompt},
                 {"role": "user", "content": f"Sub-batch {n} of 4 - generate 50 examples per the quota and hard output rules. JSONL only, no fences, no commentary."}]
        t = time.time()
        text, fr = call(convo)
        cont = 0
        while fr == "length" and cont < 6:
            convo += [{"role": "assistant", "content": text},
                      {"role": "user", "content": "Truncated. Continue exactly from the cut point, no repeats. JSONL only."}]
            more, fr = call(convo)
            text += more
            cont += 1
        g = good_lines(text)
        with out.open("a", encoding="utf-8") as f:
            f.write("\n".join(g) + "\n")
        total += len(g)
        print(f"sub-batch {n}: {len(g)} valid, {cont} continuations (finish={fr}) in {time.time()-t:.0f}s, total {total}")
    print(f"DONE: {total} lines in {out}")
