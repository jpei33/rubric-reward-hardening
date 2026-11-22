"""Per-call API cost ledger with hard per-phase budget caps.

Every API call this project makes is logged as one JSONL line (results/cost_ledger.jsonl) with the
usage the provider reported, so spend is attributable per phase even when the same API keys are used
by other projects. Prices come from configs/costs.yaml, caps from configs/budget.yaml.

    from lhr.lab.cost_ledger import Ledger
    led = Ledger()                                   # loads configs, opens results/cost_ledger.jsonl
    led.check("phase1", est_usd=0.02)                # raises BudgetExceeded BEFORE an over-cap call
    led.log("phase1", "deepseek-v4p1-flash", input_tokens=6000, cached_tokens=0, output_tokens=900,
            kind="judge", batch=False, meta={"run": ..., "criterion": ...})

CLI:  python -m lhr.lab.cost_ledger            # spend by phase / model / kind vs caps
"""

from __future__ import annotations

import argparse
import json
import threading
import time
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
_PREFIXES = ("accounts/fireworks/models/", "fireworks/", "anthropic/", "openai/", "vllm/")


class BudgetExceeded(RuntimeError):
    pass


def model_key(model: str) -> str:
    m = model
    for p in _PREFIXES:
        if m.startswith(p):
            m = m[len(p):]
    return m


class Ledger:
    def __init__(self, path: str | Path | None = None, costs_path: str | Path | None = None,
                 budget_path: str | Path | None = None):
        self.path = Path(path) if path else REPO_ROOT / "results" / "cost_ledger.jsonl"
        self.prices = yaml.safe_load(Path(costs_path or REPO_ROOT / "configs" / "costs.yaml").read_text()) or {}
        self.caps = yaml.safe_load(Path(budget_path or REPO_ROOT / "configs" / "budget.yaml").read_text()) or {}
        self._lock = threading.Lock()
        self._spent: dict[str, float] = {}
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    r = json.loads(line)
                    self._spent[r["phase"]] = self._spent.get(r["phase"], 0.0) + r["usd"]

    # ---- pricing -------------------------------------------------------------------------
    def price(self, model: str, input_tokens: int = 0, cached_tokens: int = 0, output_tokens: int = 0,
              batch: bool = False) -> float:
        """USD for one call. input_tokens is the TOTAL prompt size; cached_tokens is the cached part of it.
        Output tokens include any reasoning/thinking tokens (providers bill them as output)."""
        key = model_key(model)
        if key not in self.prices and "--" in key:  # tinker-<profile>--<checkpoint tag> is priced as its profile
            key = key.split("--", 1)[0]
        if key not in self.prices:
            raise KeyError(f"no price for model {key!r} in configs/costs.yaml")
        p = self.prices[key]
        cached_rate = p.get("cached_input")
        if cached_rate is None:  # unknown cache price -> assume no discount (conservative)
            cached_rate = p["input"]
        uncached = max(input_tokens - cached_tokens, 0)
        usd = (uncached * p["input"] + cached_tokens * cached_rate + output_tokens * p["output"]) / 1e6
        if batch:
            usd *= p.get("batch_discount", 1.0)
        return round(usd, 6)

    # ---- budget --------------------------------------------------------------------------
    def spent(self, phase: str) -> float:
        return round(self._spent.get(phase, 0.0), 6)

    def cap(self, phase: str) -> float | None:
        return self.caps.get(phase)

    def check(self, phase: str, est_usd: float) -> None:
        cap = self.cap(phase)
        if cap is None:
            return
        with self._lock:
            if self._spent.get(phase, 0.0) + est_usd > cap:
                raise BudgetExceeded(
                    f"{phase}: spent ${self.spent(phase):.2f} + est ${est_usd:.2f} would exceed cap ${cap:.2f} "
                    f"(configs/budget.yaml)")

    # ---- logging -------------------------------------------------------------------------
    def log(self, phase: str, model: str, input_tokens: int = 0, cached_tokens: int = 0,
            output_tokens: int = 0, kind: str = "judge", batch: bool = False, estimated: bool = False,
            meta: dict | None = None) -> float:
        usd = self.price(model, input_tokens, cached_tokens, output_tokens, batch)
        rec = {"ts": round(time.time(), 3), "phase": phase, "model": model_key(model), "kind": kind,
               "input_tokens": input_tokens, "cached_tokens": cached_tokens, "output_tokens": output_tokens,
               "batch": batch, "estimated": estimated, "usd": usd, "meta": meta or {}}
        with self._lock:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")
            self._spent[phase] = self._spent.get(phase, 0.0) + usd
        return usd


def summary(path: str | Path | None = None):
    import pandas as pd
    led = Ledger(path)
    if not led.path.exists() or led.path.stat().st_size == 0:
        print("ledger empty")
        return None
    df = pd.read_json(led.path, lines=True)
    by = df.groupby(["phase", "kind", "model"]).agg(calls=("usd", "size"), usd=("usd", "sum"),
                                                   in_tok=("input_tokens", "sum"),
                                                   cached=("cached_tokens", "sum"),
                                                   out_tok=("output_tokens", "sum")).round(4)
    print(by.to_string())
    for ph, tot in df.groupby("phase")["usd"].sum().items():
        cap = led.cap(ph)
        print(f"{ph}: ${tot:.2f}" + (f" of ${cap:.0f} cap" if cap else ""))
    return by


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Show API spend by phase/model vs budget caps.")
    ap.add_argument("--path", default=None)
    summary(ap.parse_args().path)
