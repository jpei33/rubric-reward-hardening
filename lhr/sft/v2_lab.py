"""D2 v2 SFT, the Tinker side (LAB's python: tinker + tinker_cookbook + lab_core). Settings: configs/d2v2.yaml.

    bash scripts/d2v2.sh render NAME          # tokenize + eval-match checks (same as v1 render.py)       ($0)
    bash scripts/d2v2.sh nll NAME [NAME...]   # mean NLL per assistant token under the BASE student     (prefill)
    bash scripts/d2v2.sh train NAME [--dry]   # LoRA SFT -> results/d2v2/train/NAME/, checkpoint every step
    bash scripts/d2v2.sh probe NAME [--every k]   # forgetting probe at every k-th checkpoint + final     (prefill)

`nll` is the learnability check: the lower the base student's NLL on a dataset, the closer that data is to what the
student already does, and the smaller the updates SFT needs (v1 lesson: big updates overwrote base's skill).
`probe` is v1's forgetting probe (lhr/sft/probe.py: NLL of base's own successful 48K LAB eval runs, reasoning on),
run on each checkpoint of a v2 run; the gate (python -m lhr.sft.v2 gate NAME) reads results/d2v2/train/NAME/forgetting.json.
Imports v1 helpers by file path (render.py check_example, probe.py base_runs/lab_dicts/score, train.py FixedDataset).
"""

from __future__ import annotations

import argparse
import asyncio
import hashlib
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import chz
import tinker
import yaml
from tinker_cookbook.hyperparam_utils import get_lr
from tinker_cookbook.renderers import TrainOnWhat, get_renderer
from tinker_cookbook.supervised import train as sft
from tinker_cookbook.supervised.common import datum_from_model_input_weights
from tinker_cookbook.supervised.types import SupervisedDatasetBuilder
from tinker_cookbook.tokenizer_utils import get_tokenizer, register_tokenizer

from lab_core.harness.tools import get_all_tool_definitions

PROFILE = "tinker-nemotron256-think"
TRAIN_PRICE = 0.80   # $/1M training tokens, 256K row (configs/costs.yaml)


def load(repo: Path, rel: str, name: str):
    spec = importlib.util.spec_from_file_location(name, repo / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cfg(repo: Path) -> dict:
    return yaml.safe_load((repo / "configs/d2v2.yaml").read_text(encoding="utf-8"))


def read_rows(repo: Path, name: str, only_ok: bool) -> list[dict]:
    rows = [json.loads(l) for l in (repo / f"data/d2v2/sft/{name}.jsonl").read_text(encoding="utf-8").splitlines() if l]
    if not only_ok:
        return rows
    st = repo / f"data/d2v2/sft/render_stats_{name}.jsonl"
    if not st.exists():
        raise SystemExit(f"no {st.relative_to(repo)}: bash scripts/d2v2.sh render {name}")
    ok = {json.loads(l)["run_id"] for l in st.read_text().splitlines() if l and json.loads(l)["ok"]}
    keep = [r for r in rows if r["run_id"] in ok]
    if len(keep) != len(rows):
        print(f"{name}: {len(rows) - len(keep)} examples failed render checks -> excluded")
    return keep


def datums_for(repo: Path, rows: list[dict], reduction: str):
    pa = load(repo, "lhr/rl/policy_adapter.py", "lhr_policy_adapter")
    renderer = get_renderer(rows[0]["renderer"], get_tokenizer(pa.NEMOTRON), model_name=pa.NEMOTRON)
    tools = get_all_tool_definitions(enable_finish=True)
    out, ntok, nloss = [], [], []
    for r in rows:
        conv = pa.to_renderer_messages(renderer, r["messages"], tools, thinking=pa.is_thinking_renderer(r["renderer"]))
        mi, w = renderer.build_supervised_example(conv, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
        out.append(datum_from_model_input_weights(mi, w, max_length=None, reduction=reduction))
        ntok.append(mi.length)
        nloss.append(int((w > 0).sum()))
    return out, ntok, nloss, pa


# ---------------------------------------------------------------------------------------------------------------
def cmd_render(a, repo: Path) -> None:
    rmod = load(repo, "lhr/sft/render.py", "lhr_render")
    pa = rmod.load_policy_adapter(repo)
    tok = get_tokenizer(pa.NEMOTRON)
    tools = get_all_tool_definitions(enable_finish=True)
    for name in a.names:
        exs = read_rows(repo, name, only_ok=False)
        renderer = get_renderer(exs[0]["renderer"], tok, model_name=pa.NEMOTRON)
        rows = []
        for ex in exs:
            r = rmod.check_example(ex, renderer, tools, pa)
            rows.append(r)
            if not r["ok"]:
                print(f"  FAIL {r['run_id']}: prefix {r['eval_prefix_mismatch_turns']} parse "
                      f"{json.dumps(r['parse_mismatch'])[:600]} fits {r['fits_context']}")
        (repo / f"data/d2v2/sft/render_stats_{name}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        print(f"{name}: {sum(r['ok'] for r in rows)}/{len(rows)} ok | tokens {sum(r['tokens'] for r in rows):,} "
              f"(loss on {sum(r['train_tokens'] for r in rows):,}) | longest {max(r['tokens'] for r in rows):,}")


async def _nll(client, datums) -> list[float]:
    from tinker_cookbook.supervised.nll_evaluator import SamplerNLLEvaluator
    res = await asyncio.gather(*[SamplerNLLEvaluator([d], name="x")(client) for d in datums])
    return [r["x/nll"] for r in res]


def cmd_nll(a, repo: Path) -> None:
    async def go():
        service = tinker.ServiceClient()
        pa = load(repo, "lhr/rl/policy_adapter.py", "lhr_policy_adapter")
        client = service.create_sampling_client(base_model=pa.PROFILES[PROFILE][0])
        report = {}
        for name in a.names:
            rows = read_rows(repo, name, only_ok=False)
            datums, _, loss_tok, _ = datums_for(repo, rows, "none")
            per = await _nll(client, datums)
            mean = sum(p * n for p, n in zip(per, loss_tok)) / max(1, sum(loss_tok))
            report[name] = {"examples": len(rows), "loss_tokens": sum(loss_tok), "nll": round(mean, 4),
                            "per_example": {r["run_id"]: round(p, 4) for r, p in zip(rows, per)}}
            print(f"{name:14s} {len(rows):4d} examples, {sum(loss_tok):>9,} loss tokens | base-student NLL {mean:.4f}")
        out = repo / "results/d2v2/nll.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        old = json.loads(out.read_text()) if out.exists() else {}
        out.write_text(json.dumps({**old, **report}, indent=1))
        print(f"-> {out.relative_to(repo)}   (v1 reference: base's own runs ~0.11, see results/d2/diag/forgetting.json)")
    asyncio.run(go())


# ---------------------------------------------------------------------------------------------------------------
class _Data:
    def __init__(self, datums, batch_size, seed):
        self.datums, self.batch_size, self.seed = datums, batch_size, seed
        self.order = list(range(len(datums)))

    def set_epoch(self, seed: int = 0):
        import random
        self.order = list(range(len(self.datums)))
        random.Random(self.seed * 1000 + seed).shuffle(self.order)

    def __len__(self):
        return math.ceil(len(self.datums) / self.batch_size)

    def get_batch(self, i):
        return [self.datums[j] for j in self.order[i * self.batch_size:(i + 1) * self.batch_size]]


@chz.chz
class V2Builder(SupervisedDatasetBuilder):
    repo: str
    name: str
    batch_size: int
    seed: int

    def __call__(self):
        repo = Path(self.repo)
        datums, _, _, _ = datums_for(repo, read_rows(repo, self.name, only_ok=True), "mean")
        return _Data(datums, self.batch_size, self.seed), None


def cmd_train(a, repo: Path) -> None:
    c = cfg(repo)["train"]
    rows = read_rows(repo, a.name, only_ok=True)
    datums, ntok, nloss, pa = datums_for(repo, rows, "mean")
    base256 = pa.PROFILES[PROFILE][0]
    register_tokenizer(base256, lambda: get_tokenizer(pa.NEMOTRON))
    lr = get_lr(base256) * c["lr_mult"]
    per_epoch = math.ceil(len(datums) / c["batch_size"])
    nloss = sum(nloss)
    print(f"{a.name}: {len(datums)} examples, {sum(ntok):,} tokens/epoch ({nloss:,} with loss), {per_epoch * c['epochs']} "
          f"steps ({c['epochs']} epochs x batch {c['batch_size']}), LoRA {c['lora_rank']}, lr {lr:.3g} "
          f"({c['lr_mult']} x get_lr), checkpoint every {c['save_every']} step(s) | est. Tinker "
          f"${sum(ntok) * c['epochs'] / 1e6 * TRAIN_PRICE:.2f}")
    if a.dry:
        return
    out = repo / "results/d2v2/train" / a.name
    out.mkdir(parents=True, exist_ok=True)
    conf = sft.Config(
        log_path=str(out), model_name=base256, recipe_name="lhr_d2v2_sft", renderer_name=rows[0]["renderer"],
        dataset_builder=V2Builder(repo=str(repo), name=a.name, batch_size=c["batch_size"], seed=c["seed"]),
        learning_rate=lr, lr_schedule="linear", num_epochs=c["epochs"], lora_rank=c["lora_rank"],
        save_every=c["save_every"], eval_every=0, session_name=f"lhr-d2v2-{a.name}")
    t0 = time.time()
    asyncio.run(sft.main(conf))
    ck = [json.loads(l) for l in (out / "checkpoints.jsonl").read_text().splitlines() if l]
    mets = [json.loads(l) for l in (out / "metrics.jsonl").read_text().splitlines() if l] \
        if (out / "metrics.jsonl").exists() else []
    nll = [m["train_mean_nll"] for m in mets if "train_mean_nll" in m]
    card = {"name": a.name, "profile": PROFILE, "base_model": base256, "renderer": rows[0]["renderer"],
            "checkpoints": {x["name"]: x.get("sampler_path") for x in ck if x.get("sampler_path")},
            "eval_model_prefix": f"vllm/{PROFILE}--d2v2{a.name}-", **c, "learning_rate": lr,
            "lr_get_lr": get_lr(base256), "examples": len(datums), "tokens_per_epoch": sum(ntok),
            "loss_tokens_per_epoch": nloss, "steps": len(nll),
            "data_sha256_16": hashlib.sha256((repo / f"data/d2v2/sft/{a.name}.jsonl").read_bytes()).hexdigest()[:16],
            "train_nll": [round(x, 4) for x in nll], "wall_seconds": round(time.time() - t0),
            "est_cost_usd": round(sum(ntok) * c["epochs"] / 1e6 * TRAIN_PRICE, 2),
            "finished_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    (out / "model.json").write_text(json.dumps(card, indent=1))
    print(f"-> {out.relative_to(repo)}/model.json | {len(card['checkpoints'])} checkpoints | train NLL "
          f"{nll[0] if nll else '?'} -> {nll[-1] if nll else '?'}")


def cmd_probe(a, repo: Path) -> None:
    pmod = load(repo, "lhr/sft/probe.py", "lhr_probe")

    async def go():
        out = repo / "results/d2v2/train" / a.name / "forgetting.json"
        card = json.loads((repo / f"results/d2v2/train/{a.name}/model.json").read_text())
        cks = list(card["checkpoints"].items())
        keep = [x for i, x in enumerate(cks) if x[0] == "final" or (i + 1) % a.every == 0]
        pa = pmod.load_pa(repo)
        renderer = get_renderer("nemotron3_ultra", get_tokenizer(pa.NEMOTRON), model_name=pa.NEMOTRON)
        tools = get_all_tool_definitions(enable_finish=True)
        rids = pmod.base_runs(repo, PROFILE, a.n)
        datums, ntok = [], []
        for rid in rids:
            conv = pa.to_renderer_messages(renderer, pmod.lab_dicts(repo / "results/runs" / rid / "lhr_messages.jsonl.gz"),
                                           tools, thinking=True)
            mi, w = renderer.build_supervised_example(conv, train_on_what=TrainOnWhat.ALL_ASSISTANT_MESSAGES)
            datums.append(datum_from_model_input_weights(mi, w, max_length=None, reduction="none"))
            ntok.append(int((w > 0).sum()))
        rep = json.loads(out.read_text()) if out.exists() else {"runs": rids, "rows": []}
        done = {r["checkpoint"]: r for r in rep["rows"]}
        service = tinker.ServiceClient()
        if "base" not in done:
            per = await pmod.score(service.create_sampling_client(base_model=pa.PROFILES[PROFILE][0]), datums)
            done["base"] = {"checkpoint": "base", "nll": sum(p * n for p, n in zip(per, ntok)) / sum(ntok), "per_traj": per}
        bnll = done["base"]["nll"]
        print(f"{len(rids)} base trajectories, {sum(ntok):,} tokens | base NLL {bnll:.4f}")
        for name, path in keep:
            if name not in done:
                per = await pmod.score(service.create_sampling_client(model_path=path), datums)
                done[name] = {"checkpoint": name, "sampler_path": path,
                              "nll": sum(p * n for p, n in zip(per, ntok)) / sum(ntok), "per_traj": per}
            d = done[name]
            d["delta_vs_base"] = round(d["nll"] - bnll, 4)
            print(f"  {name:8s} NLL {d['nll']:.4f}  change {d['delta_vs_base']:+.4f}")
            out.write_text(json.dumps({"runs": rids, "rows": list(done.values())}, indent=1))
        print(f"-> {out.relative_to(repo)} ; next: python -m lhr.sft.v2 gate {a.name}")
    asyncio.run(go())


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--repo", required=True)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("render").add_argument("names", nargs="+")
    sub.add_parser("nll").add_argument("names", nargs="+")
    t = sub.add_parser("train")
    t.add_argument("name")
    t.add_argument("--dry", action="store_true")
    p = sub.add_parser("probe")
    p.add_argument("name")
    p.add_argument("--every", type=int, default=2, help="probe every k-th checkpoint (+ final)")
    p.add_argument("--n", type=int, default=15, help="base trajectories (v1 used 15)")
    a = ap.parse_args()
    repo = Path(a.repo).resolve()
    {"render": cmd_render, "nll": cmd_nll, "train": cmd_train, "probe": cmd_probe}[a.cmd](a, repo)


if __name__ == "__main__":
    main()
