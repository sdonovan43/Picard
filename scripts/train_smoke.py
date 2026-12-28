#!/usr/bin/env python
"""Picard v0 smoke run: LoRA SFT over 203 train / 20 eval rows.

Reads the base GGUF path from $PICARD_GGUF (shard-1 of the Q4_K_XL export).
Writes the adapter to outputs/picard_smoke_v1/adapter.
Health gates (runbook section 4): assistant-token mask well under 50%;
train loss start ~1.5-2.5 settling ~0.7-1.2; a crash below 0.3 means
memorization (rerun with 1 epoch or lr 5e-5).
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRAIN = ROOT / "data/train/picard_v0_train.jsonl"
EVAL = ROOT / "data/train/picard_v0_eval.jsonl"
OUT = ROOT / "outputs/picard_smoke_v1"

gguf = os.environ.get("PICARD_GGUF", "")
if not gguf or not Path(gguf).exists():
    sys.exit("train_smoke: set PICARD_GGUF to the shard-1 GGUF path, then rerun")
if not TRAIN.exists():
    sys.exit("train_smoke: train file missing - run scripts/convert_train_data.py")

import unsloth  # noqa: F401  (must precede trl)
from datasets import load_dataset
from trl import SFTConfig, SFTTrainer
from unsloth import FastLanguageModel, is_bfloat16_supported

TARGETS = ["q_proj", "k_proj", "v_proj", "o_proj",
           "gate_proj", "up_proj", "down_proj"]

def main():
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=str(Path(gguf).parents[1]),
        gguf_file=str(Path(gguf).parent.name) + "/" + Path(gguf).name,
        max_seq_length=2048, dtype=None, load_in_4bit=True)
    model = FastLanguageModel.get_peft_model(
        model, r=16, target_modules=TARGETS, lora_alpha=16, lora_dropout=0.0,
        use_rslora=False, random_state=3407,
        use_gradient_checkpointing="unsloth")
    args = SFTConfig(
        output_dir=str(OUT), num_train_epochs=3,
        per_device_train_batch_size=4, gradient_accumulation_steps=4,
        learning_rate=2e-4, lr_scheduler_type="linear",
        logging_steps=10, eval_strategy="epoch",
        max_length=2048, assistant_only_loss=True,
        bf16=is_bfloat16_supported(),
        save_strategy="no", report_to="none")
    trainer = SFTTrainer(
        model=model,
        train_dataset=load_dataset("json", data_files=str(TRAIN))["train"],
        eval_dataset=load_dataset("json", data_files={"eval": str(EVAL)})["eval"],
        args=args, processing_class=tokenizer)
    try:
        trainer = trainer.train_on_responses_only(
            instruction_part="< |im_start|>user\n",
            response_part="< |im_start|>assistant\n")
    except AttributeError:
        print("WARN: train_on_responses_only unavailable - mask check skipped",
              file=sys.stderr)
    trainer.train()
    out = OUT / "adapter"
    trainer.save_model(str(out))
    print(f"adapter saved to {out}")

if __name__ == "__main__":
    main()
