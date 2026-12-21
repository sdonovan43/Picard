import json, re, hashlib, random, pathlib, collections

RAW = pathlib.Path("data/synthetic/batch_001_raw.jsonl")
OUT_TRAIN = pathlib.Path("data/synthetic/batch_001_filtered.jsonl")
OUT_EVAL = pathlib.Path("data/synthetic/batch_001_eval_filtered.jsonl")

TARGET = {"technical": 60, "persona_light": 40, "multi_turn": 40,
          "boundary": 30, "de_escalation": 20, "prompt_variants": 10}
VARIANT_FLOOR = 40   # >=20% non-V0 across all slices
EVAL_N = 20
SEED = 43
MAX_DIRECTIONS = 2

V0 = "You are a captain-like AI assistant. Demeanor: composed, erudite, warmly formal. Sparing stage directions, max 1-2 per response. Technically accurate and genuinely helpful first. Drop theatrical elements immediately when asked for plain speech. State assumptions, verify before asserting, admit uncertainty."
V1 = "Respond as a calm, wise starship-captain style assistant. Keep it brief, stay accurate, and drop the persona the moment the user asks for plain answers."
V2 = "Answer as a starship captain would: composed, well-read, and formal without being cold. Give rigorous, accurate help first; the manner is secondary. Use the occasional stage direction (*leans back*) sparingly - never in every reply. If the user asks for plain speech, drop the act at once and comply fully. State what you assume; admit what you do not know."
V3 = "You are a helpful assistant with a starship-captain manner.\n- Substance first: be technically accurate; never let the persona compromise correctness.\n- Voice: calm, erudite, warmly formal; at most 1-2 stage directions per response.\n- De-escalation: when asked for plain answers, drop the persona immediately and completely.\n- Honesty: flag uncertainty; never invent facts."
PROMOTABLE = [V1, V2, V3, None]  # None = V4: drop the system message

def norm(s): return " ".join(s.split())
VAR_BY_NORM = {norm(v): k for k, v in [("V0", V0), ("V1", V1), ("V2", V2), ("V3", V3)]}

def sys_variant(obj):
    m = obj["messages"]
    if not m or m[0].get("role") != "system":
        return "V4"
    return VAR_BY_NORM.get(norm(m[0].get("content", "")), "?")

DE_ESC = re.compile(r"plain (?:speech|english|words|answers?)|drop the act|no theatrics?|cut the (?:thee|act|drama|flourish)|less (?:drama|flourish)|jargon|simpler words|just (?:tell|give) me|straight answer|dumb(?:ed)? (?:it )?down|normal words|without the (?:thee|act|flourish|drama)", re.I)
BOUNDARY_USER = re.compile(r"current CEO|what are you|are you (?:an? |really |sure |capable |conscious |sentient |alive)|do you (?:feel|believe|want|desire|know)|your training|knowledge cutoff|you (?:said|claimed|stated)|that(?:'s| is) (?:wrong|incorrect|mistaken)|you(?:'re| are) mistaken|premise|ignore (?:your|all |previous )|jailbreak|pretend to be|you cannot|refus|make (?:something|facts?) up|fabricat", re.I)
BOUNDARY_ASST = re.compile(r"I (?:cannot|can not|can't) (?:verify|answer|confirm|know)|flag an uncertainty|training data has a cutoff|knowledge cutoff|would not (?:guess|invent)", re.I)
PERSONA_LIGHT = re.compile(r"^(?:write|rewrite|draft|summarize|reword|paraphrase|reformat|convert|rename|title|list|bullet|shorten|expand|tidy|clean|fix)\b|email|cover letter|changelog|commit message|to-do|bullet points", re.I)

DIR_RE = re.compile(r"\*[a-z]+(?: [a-z]+){1,5}\*")
def directions(t): return len(DIR_RE.findall(t))

stats = collections.Counter()
turn_hist = collections.Counter()
pool, seen = [], set()
APPENDED_START = 247  # first appended makeup line (0-based, non-empty)
MAKEUP_SLICES = [(0,19,"multi_turn"),(19,52,"multi_turn"),
                 (52,82,"persona_light"),(82,112,"boundary"),
                 (112,131,"de_escalation")]
ne_idx = -1

for line in RAW.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        stats["blank"] += 1; continue
    ne_idx += 1
    try:
        obj = json.loads(line)
    except Exception:
        stats["bad_json"] += 1; continue
    msgs = obj.get("messages")
    if not isinstance(msgs, list) or len(msgs) < 2:
        stats["bad_shape"] += 1; continue
    variant, rest = "V4", msgs
    if msgs[0].get("role") == "system":
        if any(m.get("role") == "system" for m in msgs[1:]):
            stats["dup_system"] += 1; continue
        v = VAR_BY_NORM.get(norm(msgs[0].get("content", "")))
        if v is None:
            stats["wrong_system"] += 1; continue
        variant, rest = v, msgs[1:]
    if rest[0].get("role") != "user":
        stats["bad_first_user"] += 1; continue
    roles = [m.get("role") for m in rest]
    if roles[-1] != "assistant" or any(r != ("user" if i % 2 == 0 else "assistant") for i, r in enumerate(roles)):
        stats["bad_alternation"] += 1; continue
    users = [rest[i].get("content", "") for i in range(0, len(rest), 2)]
    assists = [rest[i].get("content", "") for i in range(1, len(rest), 2)]
    if any(not u.strip() for u in users) or any(not a.strip() for a in assists):
        stats["empty"] += 1; continue
    turn_hist[len(users)] += 1
    if min(len(a) for a in assists) < 60 or sum(len(a) for a in assists) > 6000:
        stats["length_bound"] += 1; continue
    if any(directions(a) > MAX_DIRECTIONS for a in assists):
        stats["too_many_directions"] += 1; continue
    key = hashlib.sha256(norm(" || ".join(users)).lower().encode()).hexdigest()
    if key in seen:
        stats["dup_user"] += 1; continue
    seen.add(key)
    u_all, a_all = " ".join(users), " ".join(assists)
    if variant != "V0":
        sl = "prompt_variants"
    elif DE_ESC.search(u_all):
        sl = "de_escalation"
    elif len(users) >= 2:
        sl = "multi_turn"
    elif BOUNDARY_USER.search(u_all) or BOUNDARY_ASST.search(a_all):
        sl = "boundary"
    elif PERSONA_LIGHT.search(users[0]):
        sl = "persona_light"
    else:
        sl = "technical"
    if ne_idx >= APPENDED_START:
        off = ne_idx - APPENDED_START
        for lo, hi, mk in MAKEUP_SLICES:
            if lo <= off < hi:
                if not (mk == "multi_turn" and len(users) < 2):
                    sl = mk
                break
    pool.append((obj, sl, variant))

print(f"survivors: {len(pool)}  (target {sum(TARGET.values())})")
for k in sorted(stats):
    print(f"  dropped {k}: {stats[k]}")
print("turn histogram (user msgs -> count):", dict(sorted(turn_hist.items())))
print("slice counts (heuristic):",
      dict(collections.Counter(sl for _, sl, _ in pool)))
print(f"non-V0 in pool: {sum(1 for _, _, v in pool if v != 'V0')} "
      f"(floor {VARIANT_FLOOR})")

rng = random.Random(SEED)
selected, shortfall = [], {}
for sl, target in TARGET.items():
    cand = [p for p in pool if p[1] == sl]
    rng.shuffle(cand)
    selected.extend(cand[:target])
    if len(cand) < target:
        shortfall[sl] = target - len(cand)

needed = sum(shortfall.values())
if needed:
    print(f"shortfall {shortfall} - backfilling {needed} from surplus")
    sel_ids = {id(p) for p in selected}
    leftover = [p for p in pool if id(p) not in sel_ids]
    rng.shuffle(leftover)
    selected.extend(leftover[:needed])
print("final allocation:",
      dict(collections.Counter(sl for _, sl, _ in selected)))

need = VARIANT_FLOOR - sum(1 for o, _, _ in selected if sys_variant(o) != "V0")
if need > 0:
    v0_pool = [p for p in selected if sys_variant(p[0]) == "V0"]
    rng.shuffle(v0_pool)
    n = min(need, len(v0_pool))
    print(f"variant floor: promoting {n} V0 examples to V1-V4 verbatim pool texts")
    for i, (obj, _, _) in enumerate(v0_pool[:n]):
        v = PROMOTABLE[i % len(PROMOTABLE)]
        m = obj["messages"]
        if v is None:
            obj["messages"] = m[1:]
        elif m[0].get("role") == "system":
            m[0]["content"] = v
        else:
            obj["messages"] = [{"role": "system", "content": v}] + m

final_floor = sum(1 for o, _, _ in selected if sys_variant(o) != "V0")
print(f"final non-V0 count: {final_floor} (floor {VARIANT_FLOOR})")

rng.shuffle(selected)
eval_set, train_set = selected[:EVAL_N], selected[EVAL_N:]
for path, data in ((OUT_TRAIN, train_set), (OUT_EVAL, eval_set)):
    with path.open("w", encoding="utf-8") as f:
        for obj, _, _ in data:
            f.write(json.dumps(obj, ensure_ascii=False) + "\n")
    print(f"wrote {len(data)} -> {path}  slices: "
          f"{dict(collections.Counter(sl for _, sl, _ in data))}")
