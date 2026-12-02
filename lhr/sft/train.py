"""D2 Step 6: LoRA SFT of the student (Nemotron 3.5 Lightning, 256K row) on Tinker, one config for every arm.

Runs with LAB's python (tinker + tinker_cookbook live there), imports nothing from `lhr`:
    bash scripts/d2_train.sh dry A      # build datums locally, print steps / tokens / est. cost (no API calls)
    bash scripts/d2_train.sh train A    # train arm A on Tinker -> results/d2/train/A/ (resumable)
    bash scripts/d2_train.sh sanity A   # sample the trained model on the 4 held-out synthetic tasks (LAB eval env)

Settings (plan Step 6; identical for all arms, now and in v2): LoRA rank 32, learning rate = tinker_cookbook
hyperparam_utils.get_lr(<base>), linear decay, 3 epochs, batch 8, seed 0, loss on assistant tokens only
(TrainOnWhat.ALL_ASSISTANT_MESSAGES), per-example "mean" reduction (cookbook default: every example carries equal total
weight, whatever its length -- arms are matched on examples, not tokens). Final checkpoint only is used (no checkpoint
selection on LAB). A checkpoint is saved each epoch so an interrupted run resumes (cookbook resumes from
checkpoints.jsonl in the log dir).

Data: data/d2/sft/<arm>.jsonl (lhr.sft.build_dataset), only rows with ok=true in data/d2/sft/render_stats.jsonl
(lhr.sft.render), rendered exactly as at eval: policy_adapter.to_renderer_messages + LAB's tool schemas.

Outputs in results/d2/train/<arm>/: the cookbook's metrics.jsonl + checkpoints.jsonl, and model.json = the run card
(sampler path for eval via LHR_TINKER_MODEL_PATH, profile, all hyperparameters, data hash, loss first/last).
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import importlib.util
import json
import logging
import math
import random
import sys
import time
from pathlib import Path

import chz
from tinker_cookbook.hyperparam_utils import get_lr
from tinker_cookbook.renderers import TrainOnWhat, get_renderer
from tinker_cookbook.supervised import train as sft
from tinker_cookbook.supervised.common import datum_from_model_input_weights
from tinker_cookbook.supervised.types import SupervisedDataset, SupervisedDatasetBuilder
from tinker_cookbook.tokenizer_utils import get_tokenizer, register_tokenizer

from lab_core.harness.tools import get_all_tool_definitions


class _QuietExtensionWarning(logging.Filter):
    """The cookbook warns once per example that Nemotron's renderer lacks the 'extension property'. That is about
    reasoning stripped before the LAST USER message; our episodes have one user message, so nothing is stripped, and
    lhr/sft/render.py checks per turn that the training context == the eval prompt (54/54 pass, 2026-11-25)."""
    def filter(self, record: logging.LogRecord) -> bool:
        return "does not satisfy the extension property" not in record.getMessage()


logging.getLogger("tinker_cookbook.renderers.base").addFilter(_QuietExtensionWarning())

RANK, EPOCHS, BATCH, SEED = 32, 3, 8, 0
PROFILE = {"A": "tinker-nemotron256-think", "C": "tinker-nemotron256-nothink"}   # eval profiles (policy_adapter)
TRAIN_PRICE = 0.80   # $/1M training tokens, 256K row (configs/costs.yaml)


def load_pa(repo: Path):
    spec = importlib.util.spec_from_file_location("lhr_policy_adapter", repo / "lhr/rl/policy_adapter.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def examples(repo: Path, arm: str) -> list[dict]:
    ok = {json.loads(l)["run_id"] for l in (repo / "data/d2/sft/render_stats.jsonl").read_text().splitlines()
          if l and json.loads(l)["arm"] == arm and json.loads(l)["ok"]}
    rows = [json.loads(l) for l in (repo / f"data/d2/sft/{arm}.jsonl").read_text(encoding="utf-8").splitlines() if l]
    keep = [r for r in rows if r["run_id"] in ok]
    if len(keep) != len(rows):
        print(f"arm {arm}: {len(rows) - len(keep)} examples not ok in render_stats.jsonl -> excluded")
    return keep


def build_datums(repo: Path, arm: str):
    pa = load_pa(repo)
    base = pa.NEMOTRON
    rows = examples(repo, arm)
    renderer = get_renderer(rows[0]["renderer"], get_tokenizer(base), model_name=base)
    tools = get_all_tool_definitions(enable_finish=True)
    datums, ntok, nloss = [], 0, 0
    for r in rows:
        conv = pa.to_renderer_messages(renderer, r["messages"], tools, thinking=pa.is_thinking_renderer(r["renderer"]))
        mi, w = renderer.build_supervised_example(conv, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
        datums.append(datum_from_model_input_weights(mi, w, max_length=None, reduction="mean"))
        ntok += mi.length
        nloss += int((w > 0).sum())
    return rows, datums, ntok, nloss


class FixedDataset(SupervisedDataset):
    """Pre-built datums; reshuffled each epoch with a fixed seed (deterministic across reruns / resumes)."""

    def __init__(self, datums: list, batch_size: int, seed: int):
        self.datums, self.batch_size, self.seed = datums, batch_size, seed
        self.order = list(range(len(datums)))

    def set_epoch(self, seed: int = 0):
        self.order = list(range(len(self.datums)))
        random.Random(self.seed * 1000 + seed).shuffle(self.order)

    def __len__(self) -> int:
        return math.ceil(len(self.datums) / self.batch_size)

    def get_batch(self, index: int) -> list:
        idx = self.order[index * self.batch_size:(index + 1) * self.batch_size]
        return [self.datums[i] for i in idx]


@chz.chz
class D2Builder(SupervisedDatasetBuilder):
    repo: str
    arm: str
    batch_size: int
    seed: int

    def __call__(self):
        _, datums, _, _ = build_datums(Path(self.repo), self.arm)
        return FixedDataset(datums, self.batch_size, self.seed), None


def data_hash(repo: Path, arm: str) -> str:
    return hashlib.sha256((repo / f"data/d2/sft/{arm}.jsonl").read_bytes()).hexdigest()[:16]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["dry", "train"])
    ap.add_argument("arm", choices=["A", "C"])
    ap.add_argument("--repo", required=True)
    ap.add_argument("--lr-mult", type=float, default=1.0,
                    help="multiply get_lr's value (2026-11-26: 0.25 after the lr 6.9e-4 run degenerated on arm C)")
    ap.add_argument("--tag", default="", help="run label: output dir results/d2/train/<arm>[-<tag>], eval model --d2<arm>[-<tag>]")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    pa = load_pa(repo)
    base256 = pa.PROFILES[PROFILE[a.arm]][0]                    # ...-BF16:peft:262144 (256K training row)
    register_tokenizer(base256, lambda: get_tokenizer(pa.NEMOTRON))  # cookbook looks the tokenizer up by model id
    lr = get_lr(base256) * a.lr_mult
    rows, datums, ntok, nloss = build_datums(repo, a.arm)
    steps = math.ceil(len(datums) / BATCH) * EPOCHS
    print(f"arm {a.arm}: {len(datums)} examples, {ntok:,} tokens/epoch ({nloss:,} with loss), {steps} steps "
          f"({EPOCHS} epochs x batch {BATCH}), LoRA rank {RANK}, lr {lr:.3g} (get_lr), base {base256}, renderer "
          f"{rows[0]['renderer']} | est. Tinker training cost ${ntok * EPOCHS / 1e6 * TRAIN_PRICE:.2f}")
    if a.cmd == "dry":
        return
    name = a.arm + (f"-{a.tag}" if a.tag else "")
    out = repo / "results/d2/train" / name
    out.mkdir(parents=True, exist_ok=True)
    cfg = sft.Config(
        log_path=str(out), model_name=base256, recipe_name="lhr_d2_sft", renderer_name=rows[0]["renderer"],
        dataset_builder=D2Builder(repo=str(repo), arm=a.arm, batch_size=BATCH, seed=SEED),
        learning_rate=lr, lr_schedule="linear", num_epochs=EPOCHS, lora_rank=RANK,
        save_every=math.ceil(len(datums) / BATCH), eval_every=0, session_name=f"lhr-d2-{name}")
    t0 = time.time()
    asyncio.run(sft.main(cfg))
    ck = [json.loads(l) for l in (out / "checkpoints.jsonl").read_text().splitlines() if l]
    final = next(c for c in reversed(ck) if c.get("name") == "final")
    mets = [json.loads(l) for l in (out / "metrics.jsonl").read_text().splitlines() if l] \
        if (out / "metrics.jsonl").exists() else []
    nll = [m["train_mean_nll"] for m in mets if "train_mean_nll" in m]
    card = {"arm": a.arm, "tag": a.tag, "profile": PROFILE[a.arm], "eval_model": f"vllm/{PROFILE[a.arm]}--d2{name}",
            "lr_mult": a.lr_mult, "lr_get_lr": get_lr(base256),
            "sampler_path": final.get("sampler_path"), "state_path": final.get("state_path"),
            "base_model": base256, "renderer": rows[0]["renderer"], "lora_rank": RANK, "learning_rate": lr,
            "lr_schedule": "linear", "epochs": EPOCHS, "batch_size": BATCH, "seed": SEED, "steps": len(nll),
            "examples": len(datums), "tokens_per_epoch": ntok, "loss_tokens_per_epoch": nloss,
            "train_on": "ALL_ASSISTANT_MESSAGES", "reduction": "mean", "data_sha256_16": data_hash(repo, a.arm),
            "train_mean_nll_first": nll[0] if nll else None, "train_mean_nll_last": nll[-1] if nll else None,
            "wall_seconds": round(time.time() - t0), "est_cost_usd": round(ntok * EPOCHS / 1e6 * TRAIN_PRICE, 2),
            "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    (out / "model.json").write_text(json.dumps(card, indent=1))
    print(json.dumps(card, indent=1))
    if nll and not nll[-1] < nll[0]:
        print("WARNING: training loss did not fall -- check before evaluating")
        sys.exit(2)


if __name__ == "__main__":
    main()
