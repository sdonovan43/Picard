#!/usr/bin/env python3
"""Assemble a synthesis prompt for a golden-anchor few-shot batch.

Reads prompts/synthesize.md, injects the V0 canonical (taken from golden
anchor line 1 and cross-checked against prompts/system_variants.md) and the
selected golden anchors, appends the slice quota, and writes
data/synthetic/batch_<id>_prompt.md. Writes nothing on any failed check.

Usage:
    python scripts/build_synth_prompt.py                       # batch 001, defaults
    python scripts/build_synth_prompt.py --batch 002 --n 100 4 5 6 11 16 21
"""
import argparse, datetime, json, pathlib, re, sys

def fail(msg):
    print(f"ABORT: {msg}", file=sys.stderr)
    sys.exit(1)

ap = argparse.ArgumentParser()
ap.add_argument("--batch", default="001")
ap.add_argument("--n", type=int, default=200)
ap.add_argument("--anchors", nargs="*", type=int,
                default=[1, 2, 3, 9, 10, 12, 15, 19, 20])
args = ap.parse_args()

if args.n < 10 or args.n % 10:
    fail("--n must be a multiple of 10, >= 10")
if not 5 <= len(args.anchors) <= 10:
    fail(f"selection rules require 5-10 anchors per batch (got {len(args.anchors)})")
if len(set(args.anchors)) != len(args.anchors):
    fail("duplicate anchor lines in selection")

root = pathlib.Path(__file__).resolve().parent.parent
anchor_lines = (root / "data/golden/anchors.jsonl").read_text(encoding="utf-8").splitlines()
pool_text = (root / "prompts/system_variants.md").read_text(encoding="utf-8")
tpl = (root / "prompts/synthesize.md").read_text(encoding="utf-8")

for n in args.anchors:
    if not 1 <= n <= len(anchor_lines):
        fail(f"anchor line {n} out of range (file has {len(anchor_lines)} lines)")
sel = {n: json.loads(anchor_lines[n - 1]) for n in args.anchors}

# V0 comes from anchor line 1 (the in-data canonical), cross-checked
# (modulo whitespace) against the pool's V0 block.
first = sel.get(1) or json.loads(anchor_lines[0])
if first["messages"][0]["role"] != "system":
    fail("anchor line 1 must open with the V0 system message")
v0 = first["messages"][0]["content"]

m = re.search(r"### V0[^\n]*\n\n((?: {4}.*\n)+)", pool_text)
if not m:
    fail("could not locate the V0 block in prompts/system_variants.md")
pool_v0 = "\n".join(l[4:] for l in m.group(1).rstrip("\n").split("\n")).strip()
if " ".join(v0.split()) != " ".join(pool_v0.split()):
    fail("V0 in anchor line 1 differs from the pool's V0 - reconcile them first")

golden = "\n".join(anchor_lines[n - 1] for n in sorted(sel))

# Fill the template's two angle-bracket placeholders.
tpl, k1 = re.subn(r"<paste the V0 string.*?>", lambda _: v0, tpl, count=1, flags=re.S)
tpl, k2 = re.subn(r"<paste 5-10 lines.*?>", lambda _: golden, tpl, count=1, flags=re.S)
if k1 != 1 or k2 != 1:
    fail(f"template placeholders not found (V0: {k1}, golden: {k2})")
if "Generate N examples" not in tpl:
    fail("template lost its 'Generate N examples' TASK line")
tpl = tpl.replace("Generate N examples", f"Generate {args.n} examples")

# Slice quota (DATA_SPEC composition), scaled to --n.
shares = [("Technical Q&A in persona", 0.30), ("Persona-light tasks", 0.20),
          ("Multi-turn conversations", 0.20), ("Boundary cases", 0.15),
          ("De-escalation", 0.10)]
quota = {name: round(frac * args.n) for name, frac in shares}
quota["Prompt variants"] = args.n - sum(quota.values())

sub = 50
per_sub = {k: round(v * sub / args.n) for k, v in quota.items()}
per_sub[list(quota)[0]] += sub - sum(per_sub.values())  # absorb rounding
variant_floor = args.n // 5  # 20% floor from synthesize.md

out = root / "data/synthetic" / f"batch_{args.batch}_prompt.md"
out.parent.mkdir(parents=True, exist_ok=True)

rows = "\n".join(f"| {k} | {v} |" for k, v in quota.items())
per_sub_txt = ", ".join(f"{v} {k}" for k, v in per_sub.items())
doc = tpl + (
    f"\n\n## Batch {args.batch} quota (N={args.n}; generate in sub-batches of {sub})\n\n"
    "| Slice | Count |\n|---|---|\n" + rows + f"\n| **Total** | **{args.n}** |\n\n"
    f"Per sub-batch of {sub}: {per_sub_txt}. "
    "Alternate rounding across sub-batches so batch totals match the table exactly.\n\n"
    f"Variant floor: at least {variant_floor} of {args.n} examples "
    f"({variant_floor * 100 // args.n}%) must carry a non-V0 system prompt (V1, V2, "
    "or V3) or no system prompt at all (V4). The prompt-variants slice counts "
    "toward this; spread the rest across the other slices. Every system prompt "
    "is copied VERBATIM from the pool below - never paraphrased, never edited.\n\n"
    "Hard output rules:\n"
    "- One JSON object per line. No code fences, no commentary, no blank lines.\n"
    "- Roles: system (optional, first, unique), then alternating user/assistant.\n"
    "- Multi-turn examples: 4-10 turns per DATA_SPEC.\n"
    "- Stage directions at most 1-2 per response, mirroring the golden examples.\n"
    "- If a sub-batch is cut off mid-line, discard the partial line and continue.\n"
    "\n## System-prompt variant pool (VERBATIM source)\n\n" + pool_text
)

out.write_text(doc, encoding="utf-8", newline="\n")
today = datetime.date.today().isoformat()
print(f"wrote {out.relative_to(root)} ({len(doc):,} chars; "
      f"anchors {sorted(sel)}; N={args.n}; V0 verified against pool)")
print("\nBATCH_LOG row to add when generation completes:")
print(f"| batch-{args.batch} | {today} | <model name> | synthesize.md | "
      f"{', '.join(str(n) for n in sorted(sel))} | pending | {args.n} | pending |")
