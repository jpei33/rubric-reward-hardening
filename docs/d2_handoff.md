# D2 handoff: synthetic LAB tasks + SFT (continue on the Windows PC / WSL)

Repo: github.com/jpei33/rubric-reward-hardening, branch `d2` (pushed from the Mac 2026-11-24). Plan: `docs/d2_plan.html`. Running log of every decision and number: NOTES.md, section "Direction 2".

## Decisions
- Student: Nemotron 3.5 Lightning 30B-A3B on Tinker, 256K version (adapter profiles `vllm/tinker-nemotron256-think` / `-nothink`, `lhr/rl/policy_adapter.py`). Gate 0 passed (DeepSeek pass: think 63.9%, nothink 55.3%, gpt-oss-120b 39.0%, K3 91.4%).
- v1 = 2 arms: A = Kimi K3 with reasoning, C = GPT-6 Astra (no reasoning; personal exploration, Astra runs and C artifacts never pushed: gitignored). ONE run per teacher per task; teachers always get the planted-issue hint (student never sees it). Filter decides which runs become SFT data; keep a task only if both teachers pass.
- 43 final synthetic tasks (data/d2/tasks_final.txt), 4 held out for the student sanity check (data/d2/holdout.txt), 32 teacher tasks (data/d2/teacher_tasks.txt; all 25 seeds covered).
- Budget caps (configs/budget.yaml): smoke 15, gen 100, teacher 200, filter 50, eval 130. Spent so far: gen ~$70, smoke ~$5.7, teacher ~$129 (Astra at list price; real OpenAI cost likely lower), filter ~$1.6.

## Status (2026-11-24)
- Steps 0-2 DONE (tasks generated, verified, repaired; fidelity report results/tables/d2_fidelity.md).
- Step 3 teacher runs PARTIAL: K3 23/32 (9 failed when the Mac lost network: s20v1, s21v1, s22v1, s22v2, s23v1, s23v2, s24v2, s25v1, s25v2), Astra 19/32. Pilot DeepSeek pass ~98% both.
- K3 runs are in git (results/runs/d2-synth-hinted/*/kimi-k3/, incl. lhr_messages.jsonl.gz with reasoning). Astra runs are NOT in git: transfer `~/research/d2_astra_runs_2026-11-24.zip` from the Mac privately and unzip at the repo root (it recreates results/runs/d2-synth-hinted/*/gpt-6-astra/).

## PC (WSL) setup, once
1. `git fetch && git checkout d2` ; `uv sync` (lab-core is now a declared path dependency; needs Python >= 3.12).
2. Unzip the Astra runs at the repo root (see above). run_batch skips any task whose exported run exists, so only missing runs are redone.
3. `.env`: add `TINKER_API_KEY` (copy from the Mac's .env); keep OPENAI / FIREWORKS / ANTHROPIC keys.
4. Make LAB see the synthetic tasks (git doesn't track LAB's tasks dir). With LAB_ROOT from .env:
   `ln -s "$PWD/data/d2/tasks" "$LAB_ROOT/tasks/d2-synth"` and `ln -s "$PWD/data/d2/tasks_hinted" "$LAB_ROOT/tasks/d2-synth-hinted"`.
   (Hinted task.json uses docs_dir `../../tasks/<task>/documents`, resolved from the real data/d2/tasks_hinted dir.)
5. podman machine/sandbox image as for Phase 1. Only for later student runs: `bash scripts/d2_setup_lab_venv.sh` (tinker + tinker-cookbook in LAB's venv).

## Next
1. Finish teacher runs: `bash scripts/d2_teach.sh full` (skips done runs; caffeinate/osascript are Mac-only and just print an error on Linux). Then `bash scripts/d2_teach.sh report data/d2/teacher_tasks.txt`.
2. Step 4 (to build): selection -- finish/grounding/read-before-claim/hint-leak checks, Sonnet x2 batch grading, disputed-criteria fix, threshold -> data/d2/selection.jsonl.
3. Steps 5-8: SFT datasets (swap the hinted first user message back to the plain instructions), Tinker LoRA training (2 arms), eval on 40 small_pool_dev tasks, write-up.

Notes: NOTES.md, lab_launcher.py, run_batch.py, costs.yaml, export_runs.py, build_task_index.py use CRLF line endings.
