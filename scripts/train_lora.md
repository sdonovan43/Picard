# LoRA Training Runbook — Picard Smoke Run v1

Status: ready to run - P3 first smoke test - updated 2026-12-21.
Canonical record for the first LoRA run; fill in the Result log at the bottom.

## 1. Config

- Base: unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL), already on disk, no download.
  (The pre-quantized bnb-4bit build is 45.4 GB and does not fit 24 GB VRAM.)
- Method: direct GGUF LoRA - gguf_file + gguf_packed=True, offload_layers="auto";
  adapter stays unmerged, llama.cpp loads it via --lora.
- LoRA: r=16, alpha=16, dropout 0, seed 3407.
  (GitHub issue title said alpha 32; corrected to 16 for a 201-row corpus.)
- Targets: q/k/v/o_proj + in_proj_qkv, in_proj_z, out_proj
  (attention + Gated DeltaNet, ~14M params).
- NOT gate/up/down_proj - those hit all 256 routed experts per layer (~0.9B params).
- Training: 2 epochs (~50 steps), lr 1e-4 cosine, warmup 10%, wd 0.01, adamw_8bit.
- Batch: 2 x grad-accum 4 = effective 8; max_seq_length 2048.
- Loss on assistant tokens only (train_on_responses_only).

## 2. Data

- Train: data/train/picard_v0_train.jsonl - 201 rows (21 golden + 180 filtered batch-001)
- Eval: data/train/picard_v0_eval.jsonl - 20 rows, held out, zero train/eval overlap
- Regenerate: python scripts/convert_train_data.py

## 3. Preconditions

1. Stop the inference model in Unsloth Studio (it holds ~22.5 GiB VRAM;
   training aborts below 8 GiB free).
2. Locate the GGUF shard-1 and export its path as PICARD_GGUF
   (search ~/.cache/huggingface/hub and ~/.unsloth for "*Q4_K_XL*00001*.gguf").
3. Needs transformers >= 5.18, trl 1.15, recent unsloth. If the guard fails,
   build a dedicated venv (.venv-train) - do NOT upgrade the Studio venv.

## 4. Run

    cd /c/GitHub/Picard
    python scripts/train_smoke.py

Expect 1-4 min kernel compile, then single-digit seconds/step; ~10-20 min total.

Health checks:
- Mask check must print well under 50% (expect ~15-35%). At/above 50%,
  masking failed - stop and debug before trusting anything.
- Train loss: start ~1.5-2.5, settle ~0.7-1.2. A crash below 0.3 on 200 rows
  = memorization - drop to 1 epoch or lr 5e-5.
- Eval loss rising after falling = overfit tell.

## 5. Probe

Persona must show WITHOUT the system prompt. Run both and compare:

    python scripts/probe_persona.py
    python scripts/probe_persona.py outputs/picard_smoke_v1/adapter

Pass: Picard cadence even bare; capital of Australia, 27x43=1161, and the
boundary probe all handled; no verbatim Batch-001 parroting.

## 6. Result log (fill in after the run)

- Date / VRAM free at start / mask-check %:
- Train loss start -> end / eval losses / runtime:
- Probe verdict (pass / fail / partial + why):
- Decision: scale to batch 002+ data / adjust config / stop

Artifacts: outputs/picard_smoke_v1/adapter + config.json (gitignored;
the numbers above are the record).
