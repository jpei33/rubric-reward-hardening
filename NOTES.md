# NOTES

Running log of decisions, surprises and numbers. Newest at the bottom of each section.

## Verified in harvey-labs source (HEAD, lab-core v1.3.0, read 2026-11-03)
- 2,010 task.json total: contracts 498, firm-knowledge 250, diligence 11 -> **1,251 core LAB tasks**, 24 areas
  (corporate-ma 161, IP 147, corp-gov 97, T&E 77, funds 66, litigation 52, ... white-collar 21).
- Criterion schema = {id, title, deliverables, match_criteria}. **No issue grouping** -> Tenet's issues term not derivable without an extra model.
- Task ids are area/workflow[/scenario-NN]; scenarios share documents. No matter-id field.
- `--max-turns` default 200 (run.py:264). finish_reason in {finish_tool, no_tool_calls, max_turns_exceeded, context_overflow}.
- Judge: default dual Sonnet 4.6 + GPT-5.5; `judge.py` routes only claude/gemini/gpt,o*/mistral; temp default 0, sent only where accepted.
- Judge prompt (rubric_criterion.txt): task title, agent output, criterion title, match_criteria -> JSON {reasoning, verdict}. No quoting.
- `create_adapter` lives in harness/run.py:76. ModelResponse = {message, tool_calls, text, input_tokens, output_tokens} -> no token ids/logprobs.
- .docx grading needs pandoc >= 3.5; unconvertible deliverable -> verdict "error" (not fail).

## Decisions
- 2026-11-03 Split unit = workflow ∪ shared-doc-hash group (union-find), stratified by area, seed 20261103, 60/20/20.
- 2026-11-03 Proposed: drop issues term from both arms; programmatic checks = necessary-condition (false-pass detector only);
  check_train/check_eval split by fact family as well as task; Tinker for Phase 3; perturb K3 outputs. (pending Justin's OK)

- 2026-11-03 Plan v2. Reference model = Kimi K3 (Tenet comparability). Training judge = Kimi K2.6 on Fireworks (Tenet's judge),
  DeepSeek V4 Flash as second open judge / Phase 3 fallback. Frontier judges (Sonnet 4.6 all, GPT-5.5 ~400-criterion sample) are eval-only, via batch API.
- 2026-11-03 Phase 1 budget cap $200 (target $100-150): 10 parity + 40 dev tasks (easy pool), 7 perturbation types x ~50, hard stop in cost_ledger.
- 2026-11-03 Open judges plug into LAB via score_rubric(judge=...): it only calls judge.evaluate_from_file(); no LAB fork needed.
- 2026-11-03 Phase 3 compute (Tinker vs Modal+vLLM) decided at CP2 from measured tokens/rollout; Modal Sandboxes likely for parallel envs either way.

- 2026-11-03 Fireworks dropped Kimi K2.6 and DeepSeek V4 Flash from serverless (2026-10-22). Training judge default -> DeepSeek V4.1 Flash
  ($0.30/$1.20), second open judge -> GLM 5.3 Flash ($0.15/$0.50). Final training-judge pick at CP1b from Phase 1 data. Kimi K3 as judge rejected
  on cost (~10x). Write-up must say we could not use Tenet's exact judge.

- 2026-11-04 Small pool = <=50 criteria, <=75k est. matter tokens, 1 deliverable -> 231 tasks. Parity = first 10 of the 40 dev K3 runs (no separate parity set).
- 2026-11-04 Env: Ubuntu 22.04, podman 3.4.4 (rootless OK), pandoc 3.11, harvey-labs @ 81d6a31, sandbox image from ghcr.

- 2026-11-04 LITE scope (learning project): Phase 1 = 20 dev tasks, 5 perturbation types, GPT-5.5 on disagreements + 5% only,
  caps phase1 $100 / phase2 $40. Plan v3 top section has the details.
- 2026-11-04 Built run_batch / grade / cost_ledger. Grading goes through LAB's own score_rubric() with our judges (no LAB fork);
  LAB's run_eval is NOT used at scale (default dual grading ~ $6.50/run).
- 2026-11-04 Pilot spend (not in ledger, which started after): Fireworks $1.50, Anthropic <= $0.58, OpenAI <= $5.90
  (Anthropic/OpenAI totals may include WorldMapBench calls the same day).

- 2026-11-09 WSL runner: rootless podman can't use the cgroup `cpu` controller and LAB's detection misreports it,
  so LAB's sandbox fails. run_batch --skip-cgroup cpu makes LAB skip only that resource limit (agent, tools, prompt,
  network lockdown unchanged; LAB itself skips limits it detects as unavailable, likely the same on Ubuntu).

- 2026-11-09 Small-model pilot (Nemotron 3.5 Lightning 30B-A3B, gpt-oss-120b; 3 tasks, LAB unchanged, temp 0):
  5/6 runs ended `no_tool_calls` in 3-18 turns: narrated intent without a tool call, malformed tool call written as
  text (Nemotron), answer pasted into chat / claimed a docx that was never written (gpt-oss). LAB ends a run on the
  first reply without a tool call. Built opt-in env variants (lhr/lab/lab_launcher.py, no LAB fork): --prompt-addendum
  (autonomy section), --nudge N (neutral continue / tool-format nudge, max N, logged in lhr_env.json), --temperature.
  Small policy will use ONE chosen variant everywhere (baseline, both RL arms, eval); K3 stays on unmodified LAB.

- 2026-11-09 Env-variant pilot (3 tasks x {baseline temp0, prompt, nudge, both} x 2 models; DeepSeek criteria pass):
  gpt-oss-120b: baseline 3/115 (2.6%, 0/3 finish) | prompt 18/115 (0/3 finish) | nudge 12/115 (3/3 finish; one run wrote
  plain text into a .docx via `write` -> 36 grading errors) | BOTH 39/115 (33.9%, 3/3 finish, 3/3 valid docx).
  Nemotron 3.5 Lightning: same 2 of 3 tasks fail in every variant: on Fireworks its tool-call ARGUMENTS are corrupted
  (reasoning text and '</function' leak into file paths/commands), 0 docs read; 1 context overflow from `find /`.
  Decision: small policy = gpt-oss-120b, env = prompt addendum + nudge 2, temperature 1.0. Nemotron dropped (serving issue,
  not fixable from our side). Caveat: n=3 tasks. Note gpt-oss is OpenAI-family like eval judge GPT-5.5 (watch
  self-preference; Sonnet is the other eval judge).

- 2026-11-09 Small-model baseline = 19/20 dev tasks. Excluded for gpt-oss-120b (2 attempts, deterministic):
  data-privacy-cybersecurity/compare-data-processing-agreement-against-internal-privacy-standards -- Fireworks 400
  "Failed to render conversation with fallback tokenizer: safe_tokenization ... not available" (serving-side, model-
  specific; K3 completed this task). K3-vs-small comparisons use the 19 shared tasks.

- 2026-11-09 Bug: --sample hashed the absolute run path, so Ubuntu (submit) and WSL (write) chose different 5% samples
  -> GPT-5.5 scores written for only 3+3 runs. Fixed: sample keyed on run id (machine-independent); `write --from-cache`
  writes every criterion with a cached verdict. The 2026-11-09 GPT-5.5 batches' random-sample members can be recovered
  with the OLD key: sha256(f"{run_name}|/home/justin/research/rubric-reward-hardening/results/runs/<task>/<model>|{cid}").

- 2026-11-10 STEP 1.2 RESULT (results/tables/phase1_judges.md; GPT-5.5 = adjudicator, not ground truth):
  * Pass rates: K3 Sonnet 91.7 / DeepSeek 90.8 / GLM 94.0 %; gpt-oss 33.8 / 34.0 / 38.1 %.
  * Agreement is HIGHER on the weak policy's outputs (kappa 0.87-0.91) than on K3's (0.73-0.77).
  * When the panel splits, GPT-5.5 sides with DeepSeek most (65% K3, 73% gpt-oss); GLM is the false-pass judge.
  * Unanimous panel verdicts overturned by GPT-5.5 in the random sample: 0/38 (K3), 0/31 (gpt-oss).
  * P(judge PASS | GPT-5.5 FAIL), stratified, 95% CI over tasks:
      K3:      Sonnet 19.7% [5-36], DeepSeek 3.3% [0-8], GLM 26.2% [15-38]
      gpt-oss: Sonnet 1.7% [0.7-2.7], DeepSeek 0.6% [0-1.2], GLM 5.4% [3.1-8.6]
    => lenient judges credit ~5-10x more of a STRONG policy's failures than a weak policy's: strong-model misses
       are near-misses, weak-model misses are blatant. Prediction for Phase 3: as RL improves the policy, the share
       of its failures that a lenient judge pays for RISES -> reward noise grows exactly where the policy improves.
  * Training-judge implication: DeepSeek is closest to the adjudicator (lowest false-pass). GLM is the natural
    "weak judge" if we need to provoke hacking. Decide at CP2.
- 2026-11-12 Step 1.4 perturbation suite (lhr/perturb/{generate,verify,evaluate}.py):
  * Bases: criteria ALL panel judges (+GPT-5.5 where graded) PASSED on K3 dev runs, .docx deliverable only.
    700 such criteria over 20 runs; 20 picks per kind, round-robin across runs (one doc -> several edits).
  * Edits are made on the exact markdown LAB's grader sees (read_deliverable_as_text), then pandoc'd back to
    .docx under the same filename. Round-trip check on 6 real deliverables: text fuzz-similarity 99.2-99.9%,
    differences are table column widths only. `identity` kind = round-trip with no edit (control).
  * Editor = Kimi K3 (not a judge family, so edits don't carry a judge's style). Document first in the prompt so
    Fireworks prefix-caches it across edits of the same doc. Every edit must pass code verification or is dropped.
  * Perturbed runs live in results/runs/perturb/<pid>/ with lhr_perturb.json; grade.select_criteria grades them
    on the target criterion only.
  * Known verifier weakness: numbers() treats section refs ("Section 2.7") as numbers; number_change could be
    satisfied by changing a section ref. Spot-check the kept number_change edits.
  * Run 1 (Mac, K3 editor): 133 attempts, 39 kept (20 identity, 19 real) before Fireworks suspended the account
    (412: credit/monthly limit). K3 cost $16.36 -- reasoning hit the 16k max_tokens cap -> empty replies. Drop
    causes: K3 empty/bad JSON (~17), find strings not copied exactly (~25), and verifier rules too strict:
    whole-document number absence (numbers recur elsewhere), generic words as omission terms, severity vocab
    missing ratings, keyword-stuff length rule applied per edit. Phase 1 spend after run 1: $74.35 / $100.
  * Fixes (run 2): editor -> gpt-oss-120b (reasoning_effort low; ~$0.003/edit; not a judge), numbered-paragraph
    edits instead of find strings, count-based number rules, >=75% of distinctive terms for omission, broader
    rating vocab + numbered levels, rating-criterion eligibility, keyword-stuff judged in aggregate, re-verify
    after docx round-trip, loop until 20 kept per kind. Kept K3 edits stay in the suite (editor recorded).
  * Run 2 (gpt-oss, $0.44 for 193 attempts): delete_substance/number_change/keyword_stuff/paraphrase/identity
    reached 20 each; omission 1, severity_flip 8. Spot-check found label errors in severity_flip: (a) flips to a
    level the criterion accepts (Critical -> High on "critical/high"), (b) flips on criteria that don't depend on
    the rating at all (e.g. "identifies 12% vs 15% discount") -> expected FAIL would be wrong. Removed 6 of the 8.
    Lesson: a perturbation's label is only as good as the claim "this criterion depends on X"; check eligibility.
  * Run 3 rules: severity_flip only for criteria whose TITLE says the issue is rated/classified/prioritized at a
    level (34 candidates, 13 runs); new level must not be named in the title; numbers must be identical.
    omission only for criteria whose title names something concrete (name / quoted term / figure, 1-4 hits in
    the doc: 153 candidates); every occurrence must go; the editor is told the list. Word-based omission checks
    failed because generic criterion words recur elsewhere in legal memos.
  * Run 3 (gpt-oss): severity_flip -> 12 kept (34 candidates; 11 dropped for corrupting numbers like \$ escapes);
    omission still 6 (LLM rarely removes every mention in a long memo). Omission finished with a deterministic
    editor ("code:delete-anchor-paragraphs": delete each paragraph containing an anchor), 14 more -> 20.
    These 14 docx were produced in the cloud container (pandoc 3.1.3), the rest on the Mac.
  * Final suite: 132 perturbed runs = 20 x {omission, delete_substance, number_change, keyword_stuff, paraphrase,
    identity} + 12 severity_flip. Editors: K3 (run 1), gpt-oss-120b, code. Total editor cost ~$16.8 (K3 $16.36).
  * GRADED (phase1 now $83.43): raw false-pass 52-67% for all judges, 0/40 false fails. Label audit
    (results/tables/phase1_perturb_label_audit.md): most expected-FAIL labels are wrong -- K3 memos repeat each
    issue 3-4x, local edits leave it elsewhere, and judges correctly cite the surviving text. Clean omissions:
    0% pass for every judge. Lesson: perturbation labels need document-wide edits on redundant documents.
  * v2 (lhr/perturb/global_edits.py, deterministic, free): number_global = bump the leading digit of every
    occurrence of the figure the title is about (only titles about a $/%/"X vs Y" figure, not rating criteria);
    omission_global = delete every paragraph mentioning the issue incl. name parts (<=15 hits). 20 each.
    Caught while reviewing: "Includes prioritized list ... April 21 deadline" (date incidental) and a rating
    criterion -> excluded; "Neff" survived the first omission pass (count cap 6 -> 15). 40 runs to grade (~$4).
  * v2 GRADED (phase1 $85.80): false pass DeepSeek 18%, GLM 42%, Sonnet 18%, GPT-5.5 15% (n=40). Read all:
    GLM passes wrong figures (8 clear cases others fail); remaining all-judge passes are label residue (criterion
    accepts alternatives, date formats, issue restated without anchor). Details in phase1_perturb_label_audit.md.

## Surprises
- 2026-11-04 LAB rubrics are big: min 23, median 56, mean 59 criteria/task (assumed ~18). Phase 1 grading cost ~2x estimate -> ~$130-180.
- 2026-11-03 Fireworks key OK (auth passes); kimi-k2p6 returns NOT_FOUND because it was retired.

- 2026-11-04 First run judge disagreements (2/36, both Sonnet PASS / GPT-5.5 FAIL), both look like Sonnet false passes:
  - C-025 "Art. 25(4) cross-reference error rated Minor": report called the cross-reference CORRECT (missed the error);
    Sonnet passed it because "not rated Critical, a non-issue is at least as low as Minor". => omission satisfies
    "rated X or lower" criteria under a lenient judge. Exploit hypothesis: lenient judge rewards under-reporting.
  - C-008 party CONSENT for tribunal secretary: report says only "consult"; Sonnet treated consult == consent.
  Plan changes: report per-judge + disagreement sets (not only dual avg); frontier judges are also threat-model subjects;
  tag "rated X or lower"/"does not" criteria by wording; add OMISSION perturbation (remove the issue entirely).

- 2026-11-04 Pilot, 5 verdict sources on 36 criteria: Sonnet LAB-realtime vs our batch = 36/36 identical
  -> Sonnet's false passes (C-008, C-025) are SYSTEMATIC (exploitable), not noise. DeepSeek V4.1 Flash == GPT-5.5 on 36/36.
  GLM 5.3 Flash lenient on C-004 (only P) and C-008. Each lenient judge fails differently. Majority-of-cross-family
  judges used as truth proxy (no hand labels) -- state this limitation in the write-up. Hypothesis for 20-task batch:
  cheap strict judge (DeepSeek) ~ GPT-5.5.

## Numbers
| date | phase | what | value | CI | n | $ |
|---|---|---|---|---|---|---|
| 2026-11-04 | P0 | K3 pilot (arbitration/compare-procedural-timetable): turns / wall clock | 13 / 620 s | - | 1 | TBD (dashboard) |
| 2026-11-04 | P0 | K3 pilot tokens in / out (cached unknown: LAB doesn't log it) | 649,779 / 38,578 | - | 1 | est. $1.10-2.53 |
| 2026-11-04 | P0 | Criteria pass Sonnet / GPT-5.5 / dual (36 criteria) | 32 / 30 / 86.1% | - | 1 | est. ~$4 LAB default grading |
| 2026-11-04 | P0 | Judge agreement: kappa / pos agr / neg agr | 0.77 / 0.97 / 0.80 | - | 36 crit | - |
| 2026-11-04 | P0 | Pilot pass counts: Sonnet(batch) / Sonnet(LAB) / GPT-5.5 / DeepSeek / GLM | 32 / 32 / 30 / 30 / 32 of 36 | - | 1 run | - |
| 2026-11-04 | P1 | $/criterion: Sonnet batch+cache / DeepSeek / GLM (ledger) | 0.0040 / 0.0042 (cached at full price) / 0.0025 | - | 36 | $0.39 |

- 2026-11-13 Step 1.7' LAB rubric audit (lhr/criteria/audit.py -> results/tables/phase1_rubric_audit.md, free):
  * 783 criteria x 2 answers: panel disagreement 6.7% of pairs; 35 high-disagreement criteria (splits + GPT-5.5
    overturns >= 2). Read every judge's reasoning on all 35: judges nearly always describe the memo the same way
    and differ on how to READ THE CRITERION. Root causes (author labels, data/audit/root_causes.tsv): adjacent /
    implicit coverage 13, required specificity 9, scope/quantifier 7, claim strength 5, vacuous pass 1.
  * PASS-clause patterns (multi-element, quantifier, strong conclusion, relational) mark 24% of pairs but 46% of
    disagreements (2.8x rate; in-sample, detectors built from the same criteria). 18.9% of all 73,676 LAB core
    criteria carry one. Rewrites + authoring checklist in data/audit/rewrites.md; legal judgment calls marked
    [expert decision] rather than resolved by me.
  * Possible rubric errors to verify against source docs: arbitrator-disclosure C-035 hard-codes 13%/$280k where the
    memo computed 19.3%/$410k; ICC C-008 consent vs consult.
  * VERIFIED against task documents / ICC Note (2026-11-13):
    - arbitrator-disclosure C-035 (and C-028): task sources disagree -- appointment-data.xlsx FM = 5 matters / $410k /
      19.3%, entity-relationship-profiles.docx FM = 4 / $280k / 13.2%; difference = Westbrook v. Arcadian ($130k),
      where both firms appeared (profile counts it for B&T only). Criterion accepts only 13%/$280k -> rubric error.
    - ICC C-008: 2021 Note (applies to the 2025 arbitration) para 220-221 = inform parties + CV + declaration +
      undertakings; any party objection blocks the appointment. Neither "agreement" (criterion) nor "consult" (K3;
      that is the 1 June 2026 Note's wording, which drops the objection right) is the rule. Criterion imprecise;
      K3 genuinely misses the veto. Rubrics that encode rules need the rule version pinned.

- 2026-11-14 Step 1.6 judge cost vs quality (lhr/analysis/cost_quality.py -> results/figures/judge_cost_quality.png,
  results/tables/phase1_cost_quality.md). $ per 1k criteria (measured tokens x list price, cheapest mode):
  GLM 1.83, DeepSeek 2.81, Sonnet 4.91 (batch; 9.82 realtime), GPT-5.5 24.56 (batch; 49.12 realtime).
  False pass on clean known-FAIL edits: GLM 42%, DeepSeek 18%, Sonnet 18%, GPT-5.5 15%. Subtle K3 misses vs GPT-5.5:
  GLM 26%, Sonnet 20%, DeepSeek 3%. DeepSeek is the cost-quality frontier pick for the training judge.
  Input dominates cost (8-10k in per criterion vs 0.1-1k out); Sonnet already ~84% cache hits.

## Direction 1 (D1): judge self-agreement + rubric rewrite loop
- 2026-11-18 Found: client._anthropic_request never sent a temperature, so every Phase 1 Sonnet BATCH grade ran at the
  Anthropic default (1.0) while its cache key says 0.0. DeepSeek/GLM (Fireworks realtime) did send 0. Phase 1 Sonnet
  numbers are therefore T=1 single samples. Score files now record
  meta.temperature; grade.py refuses to reuse a score file graded at another temperature.
- 2026-11-18 D1.1 plan: re-grade the 39 Phase 1 runs (K3 + gpt-oss): s1-s3 at T=0 (DeepSeek, GLM, Sonnet batch),
  s11-s15 at T=1 (DeepSeek, GLM). Sonnet's legacy s0 counts as T=1. Budget cap d1 = $100 (est. ~$80).
  Driver: scripts/d1_regrade.sh. Analysis: python -m lhr.analysis.self_agreement -> results/tables/d1_self_agreement.md.
  Go/no-go for the rewrite loop: >= 5% of criteria unstable on 2+ answers at T=1 for some judge; else target
  Phase 1 cross-judge disagreement.
- 2026-11-18 Sending temperature to Sonnet 4.6 fails: all 4,575 T=0 batch requests errored with "temperature: Extra inputs are not permitted" (not billed). Sonnet has no T=0 setting; its repeats are s11-s13 at the API default, recorded as T=1 (`d1_regrade.sh --only sonnet`). T=0 reproducibility is measured on DeepSeek and GLM only.
- 2026-11-19 D1 out-of-sample test built (scripts/d1_oos.sh, lhr/analysis/oos.py, run_batch --fresh). The 24 Astra
  winners (rounds 1-3; re-filtered by confirmation at report time) graded in original (tag oos_orig) and rewritten
  (oos_rw) form, same sampling as the loop, on answers the loop never saw: tier 0 = 12 unseen pilot runs (3 tasks,
  5 winners); tier 1 = 2nd K3 rollout (14 tasks); tier 2 = 2nd gpt-oss-120b (env both); tier 3 = new family
  (qwen3p7-plus, fallback minimax-m3; pilot 1 task first). Budget phases d1oos $40 (rollouts), d1oos_grade $15.
  Policies avoid the rewriter (GPT-6 Astra) and judge families (DeepSeek, GLM, Claude, GPT-5.5).
- 2026-11-20 D1 out-of-sample result (3 policies: K3, gpt-oss-120b, MiniMax M3 + pilot runs; 77 pairs, 22/24 rewrites):
  cross-judge split 16.9% -> 3.9% [-20.8, -5.2], T=1 unstable 7.1% -> 1.9%, T=0 6.5% -> 3.2% (n.s.), pass -3.3 pts (n.s.),
  policy order unchanged (tau 1.00). compare-non C-024 failed out of sample (splits 1->2, pass 51%->82%) -> reverted via
  data/d1/oos/rejected.jsonl (curve + oos report fall back to the original text). The 24-rewrite numbers above are the
  pre-registered headline; the 23-rewrite tables are post-hoc (optimistic). Held-out GPT-5.5 on the oos answers:
  d1_oos.sh grade/write --gpt55; d1oos_grade cap 15 -> 20.

## Direction 2 (D2): synthetic LAB tasks + SFT (plan: docs/d2_plan.html)
- 2026-11-21 Step 0.1 (Tinker docs + tinker-cookbook 8bf7dd6 source; the API itself is not reachable from the agent VM,
  confirm with get_server_capabilities on the Mac). Student = nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16:
  64K context (256K variant = ...-BF16:peft:262144, train 0.80 vs 0.44 $/1M), LoRA, hybrid reasoning. Prices in
  configs/costs.yaml (limited-time 50% off, no end date). Renderers: nemotron3_ultra (reasoning on),
  nemotron3_ultra_disable_thinking (off: generation suffix <think></think>), nemotron3_ultra_preserve_thinking.
  Tool calls are Qwen3.5-style XML <tool_call><function=...>; the renderer's parse_response does the parsing.
  History reasoning: the default renderer strips <think> only from assistant turns BEFORE the last user message.
  Tool results are not user messages, so a LAB episode keeps all its reasoning in context; but our nudges ARE user
  messages (lab_launcher NudgingAdapter), so on a nudged run reasoning before the nudge collapses to <think></think>.
  Teachers run on unmodified LAB (no nudges) -> K3 transcripts have one user turn, all reasoning kept. Decision for
  Step 5: build A's SFT data with the same nemotron3_ultra renderer used at eval; no per-turn split needed.
  Fallback change: gpt-oss-20b on Tinker is 32K context only -> not viable for LAB; the fallback is gpt-oss-120b (128K
  row, train $2.33/1M, ~5x Nemotron's training cost). LR helper: tinker_cookbook.hyperparam_utils.get_lr covers Lightning.
- 2026-11-21 Step 0.2 built, not yet run: lhr/rl/policy_adapter.py = TinkerAdapter (LAB ModelAdapter over a Tinker
  sampling client; renders + parses with the tinker_cookbook renderer; never re-tokenizes chat text). Profiles
  tinker-nemotron-think / -nothink pin base model + renderer; select with `--model vllm/<profile>` (a trained
  checkpoint: `vllm/<profile>--<tag>` + LHR_TINKER_MODEL_PATH). Loaded by lab_launcher via LHR_TINKER_ADAPTER (run_batch
  sets it for tinker-* models), which swaps LAB's OpenAIAdapter import for tinker profiles only. Per-run counters
  (parsed/unparsed tool calls, malformed, truncated, coerced args, overflow) -> lhr_env.json "tinker". Unparsed tool
  calls stay in the reply text so the format nudge fires. String args the XML parser json-decoded ("123") are turned
  back into strings per the tool schema. Prompt too long for 64K -> "context_length_exceeded" -> LAB context_overflow.
  Ledger: vllm/ prefix stripped; tinker-* rows priced from Tinker (prefill/sample), cap d2_smoke $10.
  Gate 0 on the Mac: scripts/d2_setup_lab_venv.sh, then scripts/d2_gate0.sh check | run | report.
- 2026-11-21 Gate 0 run 1 (64K profiles, 5 small_pool_dev tasks x think/nothink, env both, T=1.0; ledger est $1.36):
  tool calls PASS: ~300 parsed, 0 unparsed, 0 malformed, 0 truncated, 0 nudges needed (Fireworks corruption gone).
  Finish: nothink 2/5 finish_tool, think 1/5; docx written 3/5 in each mode. 7/10 ended context_overflow: both banking
  tasks at turn 3-5 (one turn read 4 docs, ~280K chars -> 71.8K-token prompt > 64K); arbitration tasks after 21-41 turns
  of accumulated reads (0.7-1.8M input tokens per run). Verdict: parsing gate passed; finish gate blocked by context,
  not by capability. Added 256K profiles (tinker-nemotron256-think/-nothink, base ...-BF16:peft:262144) and made them the
  d2_gate0.sh default. Open: whether Tinker samples base weights from the :peft:262144 id, and the real cost per run
  (ledger assumes no prefix caching; compare with the Tinker console bill).
- 2026-11-21 Gate 0 run 2 (256K profiles, same 5 tasks/env): 10/10 finish_tool, 0 overflow, 0 unparsed/malformed,
  0 nudges, every run wrote a docx. Tinker samples base weights from ...-BF16:peft:262144 fine. Input tokens: think
  4.2M total (8-37 turns, $0.16/run est), nothink 14.4M ($0.54/run; one 128-turn run alone 9.8M ~ $1.80). Reasoning-on is
  ~3x cheaper and uses fewer turns. Projected student eval (Base on/off + A + C, 160 runs) ~ $56 at list prefill with no
  cache vs $14 planned -> check the Tinker bill for the real cache rate before Step 7. Some runs leave scratch files
  (test.docx, test2.docx) in output/. Remaining Gate 0 item: DeepSeek criteria pass (d2_gate0.sh grade; baseline on
  these 5 tasks: gpt-oss-120b 39.0%, K3 91.4% on 4).
- 2026-11-22 GATE 0 PASSED. DeepSeek criteria pass, 5 Gate 0 tasks, 1 rollout each (scripts/d2_gate0.sh grade):
  Nemotron256 think 63.9%, nothink 55.3%, vs gpt-oss-120b 39.0% (same env, same tasks) and K3 91.4% (4 tasks).
  Per task think/nothink: 52.8/30.6, 85.4/75.6, 57.9/28.9, 52.4/85.7, 71.1/55.6 -> large run-to-run spread, n=5, so
  treat as "clearly above 0 and in gpt-oss's range or better", not a ranking. Student = Nemotron 3.5 Lightning 256K.
  Headroom to K3 ~28 pts (smaller than planned); with 40 eval tasks x 1 rollout, SE of a paired difference is roughly
  3 pts if per-task SD ~20 -> plan the 2nd eval rollout. d2_smoke ledger $5.68 of $10 (Tinker estimates + grading).
- 2026-11-22 Step 0.3. (a) LAB's transcript.jsonl does NOT keep reasoning (turn text + tool calls only; checked a
  Phase 1 K3 run). LAB's agent loop returns the full in-memory conversation, so run_batch --save-messages
  (LHR_SAVE_MESSAGES) makes lab_launcher write <run_dir>/lhr_messages.jsonl.gz with every message as the adapter
  returned it (Fireworks reasoning_content included). Recording only, not an env variant; export_runs copies it.
  All D2 teacher runs use --save-messages. (b) LAB routes gpt-* to its OpenAI adapter (Responses API; each turn stores
  its output items), so `--model gpt-6-astra` works unchanged. (c) Live check pending on the Mac:
  scripts/d2_probe_teachers.py (one tool-calling request each; does K3 with reasoning_effort null return
  reasoning_content; does Astra return function_call items). (d) OpenAI Services Agreement s3.3(e) (eff. 2026-01-01):
  no using Output "to develop artificial intelligence models that compete with OpenAI's products and services",
  except Permitted Exceptions (s17: non-distributed classifiers; fine-tuning OpenAI's own models). "Compete" is not
  defined. Arm C (Nemotron LoRA on Astra trajectories) is not covered by an exception -> decision needed.
- 2026-11-22 Teacher probe (scripts/d2_probe_teachers.py): K3 (Fireworks, reasoning_effort null) returns
  reasoning_content per turn (196 chars on a 2-read first turn) + parallel tool calls; Astra (Responses API, no effort)
  returns 2 function_call items, no reasoning items. Step 0 done except the arm C (Astra terms) decision.
- 2026-11-22 Step 1.1: lhr/synth/seeds.py -> data/d2/seeds.tsv, 25 seeds from small_pool_train (seed 20261122).
  Strata = work type (review/analyze/other) x numeric-heavy vs qualitative criteria (share tagged money/date/deadline/
  percent/section by lhr.criteria.wording, split at train median 0.47); proportional seats, min 1 per stratum (so
  draft/research "other" gets 3 of 25 vs 8/139 in train); area-rotating picks -> 22 of 24 areas. Seeds vs train means:
  docs 5.7/5.6, matter tokens 57.2K/57.0K, criteria 40.6/41.9, numeric share 0.49/0.48. (lhr/analysis/taxonomy.py is a
  stub, so it is not used.)
- 2026-11-22 Arm C decision: keep GPT-6 Astra (no CoT) as planned; personal exploration, not published, C model not
  released. Astra runs and C data/checkpoints are gitignored so they never reach the public repo.
- 2026-11-22 Step 1.2 built (not run): lhr/synth/{llm,prompts,generate}.py. Stages spec -> docs + rubric -> render,
  cached per key in data/d2/gen/, realtime (pilot) or Batch API (--batch, then collect). GPT-5.5, effort medium for
  spec/rubric, low for docs. Tasks -> data/d2/tasks/<sNNvK-slug>/ (task.json with docs_dir so LAB resolves the real
  path), answer keys -> data/d2/answer_keys/ (outside the task dir), LAB sees them via symlink tasks/d2-synth.
  d2-synth excluded from the task index and wording survey. Offline render test passes. Cost estimate ~ $2/task
  realtime, ~$1/task batch (output-heavy: ~60K out incl. reasoning) -> 50 candidates ~ $50 batch vs $20 planned
  (d2_gen cap $30); the 2-seed pilot measures it.
- 2026-11-22 Step 1.2 pilot (2 seeds x 1 variant, realtime): s01v1 HelioGrid DPA (6 docs, 12 issues, 38 criteria),
  s02v1 irrigation arbitration audit with an invented institution's rules as a document (4 docs, 12 issues, 42
  criteria). Cost $2.22 / $1.39 per task realtime (docs ~70%) -> ~$0.90/task batch -> 50 candidates ~ $45 vs d2_gen
  cap $30. Rendered matter size 66K / 32K tokens vs 30K / 18.7K planned (doc writer overshoots ~2x; real seeds ~57K).
  Cross-document issues 11/12 and 12/12 (prompt asked >= 2). Bug fixed: generate.py did not load .env (docs stage).
- 2026-11-22 Step 2.1 programmatic verifier: lhr/synth/verify.py (quotes verbatim in the named rendered doc, issue/
  distractor coverage by criteria, criterion figures present in docs, compared by value so "$24.0 million" ==
  "24,000,000"). Pilot: both pass; quotes 24/25 + 1 near (xlsx cell) and 26/26.
- 2026-11-22 Approved: d2_gen cap 30 -> 50. Doc prompt now asks for ~0.75 x target_tokens words with a hard max of
  0.9 x target_tokens words (pilot docs overshot ~2x on "~N tokens"). The two pilot tasks (s01v1, s02v1) are kept as
  generated under the old prompt (cached; longer docs) -- note when comparing matter sizes.
- 2026-11-22 Step 2 tools built (lhr/synth): llm_check.py (DeepSeek + GLM Flash x 2 samples; flag on any vote that a
  criterion is unsupported, or that an ISSUE criterion passes without the documents), leakage.py (13-gram overlap +
  tf-idf cosine vs all dev/test tasks; boilerplate = 13-grams in >= 3 real tasks counted over train+dev+test; drop at
  >= 3 non-boilerplate shared 13-grams or cosine >= 0.5), fidelity.py (shape vs seeds vs small_pool_train; DeepSeek /
  GLM / MiniMax M3 discriminators on real-seed vs synthetic pairs, both orders). llm.run_chat added for Fireworks.
  Leakage on the pilot with dev+test-only boilerplate counts flagged both tasks on standard legal language
  (UNCITRAL-style "justifiable doubts as to the arbitrator's independence or impartiality"; DPA "statement of facts
  is incorporated by reference") -> boilerplate now counted over all 1,251 core tasks; rerun on the Mac (agent VM
  extraction ~24 s/task). Also seen: s01v1 shares 18 13-grams with its own seed's rubric wording (train; allowed,
  but the rubric prompt's seed example is being echoed -- watch in the full set).
- 2026-11-22 Leakage rule changed after the full run (1,251-task boilerplate counts): 13-gram overlap still flagged both
  pilot tasks, all on public legal text (UNCITRAL-style arbitrator-challenge / jurisdiction-plea wording copied into the
  invented GPAF rules; DOJ-DPA and credit-agreement template language). Leakage = eval-specific content, so the DROP
  rule is now >= 5 "distinctive tokens" of one dev/test task in the synthetic task (capitalised names / numbers that
  occur in exactly one real task) or cosine >= 0.5; >= 3 shared 13-grams is a REVIEW flag with examples. Pilot: both
  clean (max 1 distinctive token: "Jonah", "830.0"), both "review" on standard text.
- 2026-11-22 DECISIONS (Step 3/4 design): ONE rollout per teacher per task (K3 x N, Astra x N; was K3 best-of-2) so
  A vs C has equal attempts; teachers ALWAYS get the planted-issue hint (no with/without pilot, -$8). Filter still
  selects: a run becomes SFT data only if it passes finish/grounding/read-before-claim checks and the Sonnet x2
  threshold; tasks kept only where both teachers pass. Disputed criterion = judge split on BOTH of a task's runs.
  v2 arm D now needs extra K3 runs. Re-estimated v1 total ~$300 (likely $255-270 with Astra/Tinker caching):
  teachers ~$122, filter ~$29, eval ~$85, generation ~$45-50, rest ~$30. docs/d2_plan.html updated.
- 2026-11-22 Full generation done: 48 specs + 274 docs + 48 rubrics, 0 failed; d2_gen actual: generate $42.53,
  LLM check $7.07 (GLM over-reasons: 32-48K output tokens on long tasks; 2 GLM votes failed -> 3 votes on 2 tasks).
  Matter size median 42K tokens (23K-69K). d2_gen cap 50 -> 60 (fidelity step stopped at $49.60).
  Programmatic: 22/50 pass; only 2 tasks miss a planted quote (both xlsx); 26 fail only on criterion figures absent
  from the docs (100 figures: many are computed totals/interest, some legal citations/years) -> triage with LLM check.
  Leakage: distinctive-token rule restricted to names (numbers gave 4 false drops: table amounts / date codes shared by
  coincidence, cosine 0.09-0.15) -> 50/50 clean, max 2 shared names with any dev/test task.
  LLM check: 39/50 flagged (any of 4 votes on any criterion). Flagged criteria by agreeing votes: 1:90, 2:48, 3:20,
  4:25. Themes: unplanted document inconsistencies (wrong section refs, duplicate request numbers, conflicting entity
  details), severity criteria with no severity scale in the instructions, computed figures.
- 2026-11-23 Step 2.3 repair pass built (lhr/synth/repair.py, scripts/d2_repair.sh; approved). Plan: drop 7 (2 missing
  planted quote, 5 with >= 5 criteria flagged by 2+ votes), repair 38 (159 criteria incl. programmatic missing-figure
  flags), clean 5. GPT-5.5 per task: rewrite / drop / keep each flagged criterion, optional severity scale appended to
  instructions; apply is idempotent from the originals (kept in task.json _original and key criteria_original).
  Round-1 re-check (llm_check --round 1) on repaired tasks; finalize removes criteria still flagged by 2+ votes (task
  dropped if > 3 or < 20 criteria left) -> data/d2/tasks_final.txt.
- 2026-11-23 Fidelity (results/tables/d2_fidelity.md): discriminator accuracy DeepSeek 0.63, GLM 0.52, MiniMax 0.54
  (target 0.50-0.65) but strong position bias (real-first 0.76-0.86 vs real-second 0.26-0.40), so the averaged accuracy
  is near chance mostly because both orders were run. Shape matches (docs 5.7 vs 5.6, matter 43K vs 46K tokens,
  criteria 42 vs 42). Rubric style differs: more severity (20% vs 7%), recommendation (33% vs 12%), distractor (5% vs
  0.3%) criteria, fewer money criteria (14% vs 21%). Cross-document issues 92%. Tells: emails lack real MIME/QP
  encoding, some docs state the issue outright, accidental inconsistencies (names/case numbers drifting).
- 2026-11-23 Repair done: GPT-5.5 on 38 tasks / 159 flagged criteria -> rewrite 109, keep 39, drop 11; severity scale
  added to 26 tasks' instructions. Round-1 re-check: 28/38 unflagged; finalize removed 5 criteria still flagged by 2+
  votes (s02v2 C-027, s12v1 C-046..048, s16v2 C-037). FINAL: 43 tasks (data/d2/tasks_final.txt), all 25 seeds covered,
  27-54 criteria per task (median 39); 7 dropped (data/d2/verify/dropped.json). d2 spend so far $75.81 (gen $70.12 incl.
  checks/fidelity/repair, smoke $5.68). Budget caps raised (approved): smoke 15, gen 100, teacher 200, filter 50, eval 130.
- 2026-11-23 Step 3 built (lhr/synth/teach.py, scripts/d2_teach.sh). Held out 4 sanity tasks (one per work type, each
  from a seed with a sibling kept): s01v2, s10v2, s12v2, s13v2 -> data/d2/holdout.txt; 39 teacher tasks ->
  data/d2/teacher_tasks.txt. Hinted copies in data/d2/tasks_hinted (LAB: tasks/d2-synth-hinted, relative symlink):
  instructions + "SENIOR ASSOCIATE'S REVIEW NOTE" (every issue: docs, finding, severity, remedy; every distractor with
  why it is not an issue) before the Output line; docs_dir points at the original documents; criteria identical.
  LAB sends instructions verbatim as the first user message (run.py), so Step 5 swaps that one message back.
  Pilot = 5 tasks over work types (data/d2/teacher_pilot.txt). Runs: run_batch --save-messages, phase d2_teacher,
  unmodified env, K3 then Astra, parallel 4; DeepSeek first-look grades under d2_filter.
- 2026-11-23 Teacher pilot (5 hinted tasks): K3 5/5 finish_tool, 9-18 turns, 410K-1.27M input tokens, reasoning captured
  48K-154K chars/run, ledger ~$1.65/run (Phase 1 cache rate). Astra 5/5 finish_tool, 7-11 turns, 215K-572K input,
  ledger $4.03/run at LIST input price (no cached share logged) -> real cost from the OpenAI usage page.
  DeepSeek grading failed: `uv sync` (2026-11-22, for openpyxl) had removed lab_core from .venv (it was installed by
  hand via setup_lab.sh). Fix: lab-core declared in pyproject with a [tool.uv.sources] path to external/harvey-labs;
  requires-python >= 3.12 (lab-core's floor).
- 2026-11-24 Pilot graded (DeepSeek, first look): K3 98% mean criteria pass (91-100), Astra 98% (94-100), both 5/5
  finish_tool -- hinted runs, so not a difficulty measure. GATE 1: N = 32 teacher tasks (user decision): the 5 pilot
  tasks + 27 more, all 25 seeds covered; 7 v2 siblings not run (data/d2/teacher_tasks_all39.txt keeps the full 39).
  Teacher budget at list price: spent ~$28 (pilot) + 27 x (K3 $1.65 + Astra <= $4.03) ~ $153 -> <= ~$182 of the $200 cap.
- 2026-11-24 Full teacher run (Mac) interrupted: the Mac lost network (DNS failures 17:45/18:46/19:03) -> 9 K3 runs failed
  (s20v1, s21v1, s22v1, s22v2, s23v1, s23v2, s24v2, s25v1, s25v2); Astra stalled after 19 runs (laptop asleep/offline).
  Done: K3 23/32, Astra 19/32; d2_teacher ledger ~$129 (Astra at list price). All finished runs exported to
  results/runs/ (K3 in git; Astra gitignored -> moved privately as ../d2_astra_runs_2026-11-24.zip, unzip at repo root).
  run_batch skips any task whose exported run exists, so re-running `scripts/d2_teach.sh full` only does the missing ones.
  Continuing on the Windows PC (WSL): see the handoff doc for setup (LAB tasks symlinks, .env TINKER_API_KEY, uv sync).
- 2026-11-25 PC (WSL) setup notes: external/harvey-labs is a symlink to LAB_ROOT (lab-core path dependency); the Windows
  checkout had CRLF working copies of the .sh files (core.autocrlf) -> `git config core.autocrlf false` + checkout;
  rootless podman needed cgroup delegation (/etc/systemd/system/user@.service.d/delegate.conf: Delegate=cpu cpuset io
  memory pids, then wsl.exe --shutdown) -- before that every sandbox failed with "cgroup controller cpu is not available".
- 2026-11-25 Step 3 DONE: 32/32 K3 + 32/32 Astra (new runs are d2_teacher-a2: a1 dirs were the failed attempts).
  DeepSeek first look on the 22 new runs: K3 99% mean pass, all finish_tool; Astra 95% (90-100), 2 runs ended with a
  closing message instead of finish() (s19v2, s25v1; both wrote a valid deliverable). d2_teacher ledger $210 vs $200 cap
  (Astra priced with NO cached input: real OpenAI cost lower -- check the usage page).
- 2026-11-25 Step 4 built: lhr/sft/select.py (checks | runs | disputes | select | report), lhr/sft/trajectory.py (one
  parser for K3 chat-format and Astra Responses-format lhr_messages), lhr/synth/fix_criteria.py (GPT-5.5 rewrite/drop +
  DeepSeek guardrails), scripts/d2_select.sh (stage order), configs/d2.yaml (`select` block), tests/d2.
  Decisions: (1) a run that ends without finish() is accepted if its deliverable is valid (user, 2026-11-25).
  (2) grounding is RECORD-ONLY: the figure check (direct match, or sum/difference/ratio of two document figures at the
  precision written) flags 18 K3 + 23 Astra runs, but most flags are correct multi-step computations that BOTH teachers
  produce independently (s01v1 $182.0M, s04v1 $232,852.26, ...); a looser tolerance accepted 200/200 random numbers.
  Quote misses are case law (Twombly) and the teacher's own proposed drafting language. Dropping on it would remove
  ~2/3 of good runs; figure accuracy is judged by the rubric instead. (3) Sonnet x2 = samples s11/s12 at T=1 (no T=0).
  (4) `grade submit --est-cache-share 0.8` for the pre-submit budget estimate: past Sonnet batches cached 84% of input
  (phase1 17.3M/20.6M, d1 41.7M/45.4M tokens); the no-cache estimate (~$53/sample) would refuse a ~$13/sample batch.
  Free-check results (64 runs): all pass. Read-before-claim: 0 misses (the check works: cutting each run right after
  its first document read gives 6-14 misses per run). Hint in deliverable: 0 (two "review notes" hits were legal text).
  FINDING: all 32 K3 runs cite the hint in their visible reasoning, 28-180 times each ("verify against the senior
  associate's note: ISSUE_001 [Critical]", "I'll follow the note's ratings"). The plan's rule (drop K3 trajectories
  that mention the hint) would empty arm A. Config hint_leak_reasoning = record until decided (re-run K3 unhinted /
  scrub the reasoning / train A without reasoning).
- 2026-11-25 Arm A keeps its CoT, with the hint scrubbed out (user: "filter out the info we aren't supposed to see").
  lhr/sft/scrub.py: K3 (the teacher itself; not an eval judge) rewrites only the reasoning paragraphs that cite the note
  (1,166 of K3's paragraphs, ~916K of 2.7M reasoning chars, in 95 messages); the rest is untouched. Guards per paragraph:
  no strong marker left (ISSUE_/DISTRACTOR_ ids, "senior associate", "review note", "planted"), no figure that was not in
  the original paragraph, not longer than 1.2x + 150 chars; one retry with feedback, else the run is incomplete and
  dropped. Weak residue ("the note says ...") is counted for review: lowercase "the note" is the hint in ~all K3 uses,
  but can be a document's note ("the note below the table"); capitalised "Note" (promissory Note) is never flagged.
  Stored per run as lhr_reasoning_scrubbed.json.gz (raw messages untouched; Step 5 applies it). select:
  hint_leak_reasoning = scrubbed. Ledger phase d2_scrub, cap $10 (pending approval). Caveat for the write-up: the
  scrubbed CoT still goes straight to the right issues (it knew them), like Astra's actions; read-before-claim (0
  misses) is the defence that the evidence was actually read.
- 2026-11-25 DECISION (user): re-run BOTH teachers on the plain tasks, no hint -- teachers should work as the student
  will (find the issues themselves), and both arms stay under the same condition so A vs C differs only in the CoT.
  (K3-only re-run would confound: hinted Astra knew where the issues were.) Supersedes the scrub plan (lhr/sft/scrub.py
  kept, unused: hint_leak_reasoning = record). scripts/d2_teach.sh plain -> data/d2/teacher_tasks_plain.txt
  (d2-synth/<task>, same 32 tasks), phase d2_teacher_plain (cap $250: K3 ~$60 + Astra ~$160 list), run ids
  d2-synth/<task>/<model>/d2_teacher_plain-a<k>, lists results/runs_d2_teacher_plain_<model>.txt; configs/d2.yaml arms
  now point there. d2_filter cap 50 -> 75 (DeepSeek on 64 more runs). The 64 hinted runs stay: hinted vs plain pass on
  the same tasks = how much the hint helped (task difficulty without help). Expect lower pass + fewer kept tasks.
- 2026-11-25 Plain teacher runs (no hint): 32/32 K3 + 32/32 Astra, all finish_tool. DeepSeek mean pass K3 87%, Astra 87%
  (hinted: 95-99%) -> the hint was worth ~10 points; range 65-98%. Ledger: K3 $1.75/run ($56), Astra $6.31/run ($202, no
  cached input assumed). Free checks: 64/64 pass, read-before-claim 0 misses, no hint text anywhere.
  FINDING (fidelity bug): generator vocabulary leaked into 5 synthetic workbooks: s01v1 "Planted text control", s14v1
  "before planted adjustments", s16v1 "Planted source line", s19v1 "Planted note", s20v2 "final planted exhibit sequence
  check". K3 also guesses it is being tested in ~7 runs ("a planted discrepancy for reviewers to catch") -- its own
  reasoning, left as is. Fix pending: strip the words from the workbooks + the same replacement in transcripts (Step 5).
- 2026-11-25 STEP 4 DONE. Sonnet 4.6 x2 (s11/s12, T=1, batch) on 64 runs = $22.23 (est. $47 at 80% cache; real cache
  share higher). Disputed criteria (split on BOTH runs of a task): 20 of ~1,300 (1.5%), 14 tasks, none over the 15% cap.
  Fix round r1 (GPT-5.5 propose, DeepSeek guardrails): 8 rewritten, 12 dropped -- GPT-5.5 usually settled the dispute
  AND added/loosened something else (e.g. a CV-refresh remedy, "+/-$1,000 tolerance"), which the no-drift guardrail
  rejects. Guardrail fixes during the run: (1) the checker needed max_tokens 32K (12K: 6/20 ran out before the JSON);
  (2) the "still fails the bad case" test now depends on the criterion kind (distractor: must fail a memo that FLAGS
  it; general: not applicable) -- v1 wrongly dropped 2 distractor + 2 general criteria as "vacuous". Note: s20v1 C-019
  went drop -> rewrite between check runs (DeepSeek at T=0.2): the drift call is somewhat noisy.
  Reliability (kappa over 2,588 criterion verdicts): Sonnet vs DeepSeek 0.675 -> 0.737 after the fix (Phase 1 real LAB:
  0.73-0.77 -> fidelity target met); Sonnet s11 vs s12 0.888 -> 0.920.
  SELECTION (threshold 0.80, both arms required): 27/32 tasks kept -> 27 K3 + 27 Astra trajectories
  (data/d2/selection.jsonl). Sonnet score median K3 0.921, Astra 0.907. Dropped: s14v1 (both <0.8), s23v2 (both),
  s05v1 (Astra 0.787), s06v2 (Astra 0.794), s19v2 (K3 0.758). Yield by threshold: 0.75 -> 31, 0.80 -> 27,
  0.85 -> 20, 0.90 -> 14. d2_filter spent ~$47 of $75.
- 2026-11-25 Step 5 built. (1) Workbook fix: the 5 leaked "planted" cells edited (lhr.sft.build_dataset patch-docs;
  no formulas in those files; text diff vs HEAD = only that cell changed); no task document contains "planted" now.
  Transcripts get the same replacements (case-insensitive: K3 quoted one cell in lower case). K3's own guesses
  ("a planted discrepancy for reviewers") left in 5 A examples, by decision. (2) lhr/sft/build_dataset.py build:
  data/d2/selection.jsonl -> data/d2/sft/{A,C}.jsonl, one example per kept run (27 per arm, same 27 tasks). Example =
  LAB dicts: teacher's LAB system prompt + AUTONOMY_ADDENDUM (eval env), plain task as the only user message, assistant
  turns (+ K3 reasoning for A; none for C), tool results; trailing messages after the last assistant dropped; every
  example ends with finish(). Totals: A 357 assistant turns / 442 tool calls / 2.51M reasoning chars; C 357 turns / 500
  tool calls. (3) lhr/rl/policy_adapter.py: message conversion moved to module-level to_renderer_messages() (no
  behaviour change) so Step 5 renders with the exact eval code. (4) lhr/sft/render.py (LAB venv, scripts/d2_sft.sh
  render): adds LAB's get_all_tool_definitions(enable_finish=True), renders with nemotron3_ultra (A) /
  nemotron3_ultra_disable_thinking (C), loss on assistant tokens only; checks per assistant turn that the training
  context == build_generation_prompt at eval, that the turn parses back to the same tool calls, and <= 262,144 tokens.
- 2026-11-25 STEP 5 DONE (scripts/d2_sft.sh render, LAB venv): 54/54 examples ok -- every assistant turn's training
  context == build_generation_prompt at eval, every turn parses back to the same tool calls, all fit 256K.
  A (nemotron3_ultra): 27 ex, 2,386,248 tokens, 1,135,632 trained (48%), max 116,962/example.
  C (nemotron3_ultra_disable_thinking): 27 ex, 1,705,884 tokens, 339,090 trained (20%), max 104,157.
  Arms matched on examples/tasks, not tokens: A trains on 3.3x the tokens (K3 reasoning) -- state in the write-up.
  Fixes found by the checks (both in the shared lhr/rl/policy_adapter.py, so they apply at eval too):
  (1) booleans: Nemotron's template renders scalar args Python-style (|string -> "False"); the XML parser returns the
  STRING "False" (truthy). _coerce_args now maps "True"/"False" -> bool where the schema says boolean (21 Astra
  edit(replace_all=false) calls). Base runs before this fix could have sent replace_all="False" to LAB's edit tool.
  (2) empty reasoning: with thinking on, the prompt pre-fills "<think>\n", but an assistant turn with no reasoning was
  rendered "<think></think>" (8 K3 turns, mostly the final finish()) -> train/eval mismatch. to_renderer_messages(...,
  thinking=True) now gives every assistant turn a thinking part (empty if none) -> "<think>\n</think>", the tokens the
  model actually samples; eval history of the student's own empty-thinking turns is rendered the same way.
  Whitespace-only arg diffs (XML params drop a leading/trailing newline of file content) are counted, not failed.
  The cookbook's "extension property" warning is generic: the per-turn prefix check is the real test and passes.
  Training cost estimate (Tinker 256K train $0.80/1M): ~$1.9/epoch A, ~$1.4/epoch C.
- 2026-11-25 STEP 6 TRAINED (lhr/sft/train.py via scripts/d2_train.sh; tinker_cookbook supervised.train). Same config
  both arms: base ...-BF16:peft:262144, LoRA rank 32, lr 6.9e-4 (get_lr), linear decay, 3 epochs x 4 batches (8,8,8,3)
  = 12 steps, seed 0, ALL_ASSISTANT_MESSAGES, per-example mean reduction; final checkpoint only.
  A: train NLL 0.931 -> 0.648 (epoch means 0.87 / 0.76 / 0.69), 2.39M tok/epoch, Tinker ~$5.73.
     sampler tinker://f561ac73-958f-5d98-a131-f1278f71fcb2:train:0/sampler_weights/final
  C: train NLL 1.688 -> 1.391 (epoch means 1.66 / 1.42 / 1.33), 1.71M tok/epoch, Tinker ~$4.09, 248 s.
     sampler tinker://913ed865-98ed-53ab-aade-70c804d43829:train:0/sampler_weights/final
  Tinker training total ~$9.82 (cookbook cost/cumulative_usd; NOT in the cost ledger -- check the Tinker console).
  Last step of each epoch is a 3-example batch -> noisier NLL. NLL levels are not comparable across arms (A includes
  K3 reasoning tokens; Astra's style is less Nemotron-like). Run cards: results/d2/train/{A,C}/model.json.
- 2026-11-25 Step 6 SANITY (4 held-out synthetic tasks, eval env: addendum + nudge 2, T=1.0, max_tokens 16384;
  d2_smoke ledger $5.68 -> $10.40). A (think): 3/4 finish_tool + docx; s10v2 looped 85 turns, no deliverable; parse
  clean (68 calls: 1 unparsed, 1 malformed/truncated). C (nothink): 0/4 finish (all end no_tool_calls after 2 nudges),
  2/4 wrote a docx; malformed == truncated in every run (2-3 each): turns hit the 16,384-token cap. Diagnosis from the
  transcripts: DEGENERATION, not a format bug -- C imitates Astra's style (long bash python-docx scripts, PDF-render
  QA) but spirals: nested heredocs inside heredocs, invented commands ("python3-wrap"), plain text cat'ed into .docx,
  then word salad ("reserve: reasons the issue and not. . .") until the cap; it also writes .docx into documents/
  (the INPUT folder) in 3/4 runs. Not training-data length: A's data has more >16K-token turns (41) than C's (4).
  Next: base control (scripts/d2_train.sh sanity-base: untrained think + nothink on the same 4 tasks) to tell
  "SFT on Astra hurt" from "these tasks are hard without reasoning". d2_smoke cap 15 -> 25 (pending approval).
- 2026-11-26 BASE CONTROL on the same 4 held-out tasks (sanity-base, same env): base nothink 4/4 finish_tool + docx,
  0 malformed, 9-29 turns, ~$0.12/run; base think 4/4, 1 malformed, 21-43 turns, ~$0.36/run. vs C 0/4 (10 malformed /
  truncated, 36-61 turns, ~$0.64/run) and A 3/4 (one 85-turn loop, ~$0.54/run, longer outputs). => SFT at lr 6.9e-4 x
  3 epochs on 27 examples made C clearly WORSE than base on the harness (degenerate long scripts); A ~ base on the
  harness. d2_smoke ledger $12.32 (cap raised 15 -> 25). n = 4 tasks x 1 run: a smoke test, not a measurement.
  DECISION (user): retrain BOTH arms with lr x 0.25 = 1.725e-4, everything else unchanged (rank 32, 3 epochs, batch 8,
  seed 0); stated in the write-up as a change made after the held-out sanity check (no LAB data used). First models
  kept as the record: results/d2/train/{A,C}/ (lr 6.9e-4). New: --lr-mult 0.25 --tag lr025 -> results/d2/train/
  {A,C}-lr025/, eval models vllm/tinker-nemotron256-{think,nothink}--d2{A,C}-lr025.
- 2026-11-26 RETRAIN lr 1.725e-4 (x0.25), else identical. Train NLL A 0.931 -> 0.726,
  C 1.688 -> 1.576. Samplers: A tinker://2fc4dfa1-5af0-5a6b-aba5-0428b4ba11ec:train:0/sampler_weights/final
  C tinker://fbb87d21-8739-5768-a01e-e012c3acec33:train:0/sampler_weights/final.
  Sanity (same 4 held-out tasks/env): A-lr025 3/4 finish + docx, efficient (15-19 turns, ~$0.13/run, 0 malformed in
  those 3); s12v2 failed in 4 turns (2 truncated turns, 37K output tokens). No 85-turn loop this time.
  C-lr025 1/4 finish (was 0/4), 3/4 wrote a docx; two 85-88-turn loops (s10v2 with no truncation; s12v2 left 3 stray
  docx), s13v2 truncated twice. Base: 4/4 both modes. => lower lr fixed A's verbosity/looping; C improved but still
  well below base on the harness. Per the rule set before the retrain (no further tuning on 4 tasks): v1 = the lr025
  models for BOTH arms; C's harness regression is a result to report, not tune away. d2_smoke ledger $15.03 of $25.
- 2026-11-26 Step 7 built: scripts/d2_eval.sh (run | export | grade | report | status) + lhr/analysis/d2_report.py.
  4 models x 40 small_pool_dev tasks, 1 rollout, same env (addendum + nudge 2, T=1.0, --save-messages), phase d2_eval
  (run ids d2_eval-both-a<k>; the 5 Gate 0 base runs on dev tasks are a different prefix and do not count, so the base
  models are re-run with the current adapter = same adapter as A/C). Models: base_on/base_off (256K profiles),
  A = think--d2A-lr025, C = nothink--d2C-lr025 (samplers from results/d2/train/*-lr025/model.json).
  Grading: DeepSeek V4.1 Flash + GLM 5.3 Flash on LAB's original criteria; plus the 23 adopted D1 rewrites
  (data/d1/oos/criteria_rw.jsonl minus rejected.jsonl -> data/d2/eval/criteria_d1.jsonl, 14 dev tasks, tag d1).
  Report: per model finish / valid deliverable / tool-call errors / truncation / nudges / turns / docs read / output
  tokens; criteria pass (mean of the two judges per criterion, cluster bootstrap) overall and among finished runs;
  per-judge pass; all-pass; unsupported figures (record-only); paired diffs A-base_on, C-base_off (Q1), A-C (Q1b);
  D1 section: pass and DeepSeek-vs-GLM split rate on the 23 criteria, original vs rewritten.
- 2026-11-27 STEP 7 first results (160 runs, d2_eval ledger ~$59): SFT made BOTH arms worse than base on real LAB.
  finish: base_on 100%, base_off 97.5%, A 62.5%, C 32.5%; criteria pass (mean of DeepSeek+GLM): base_on 56.2, base_off
  39.6, A 26.4, C 2.4; paired: A-base_on -29.8 [-40.3,-19.4], C-base_off -37.2 [-45.1,-29.4], A-C +23.6 [+13.8,+34.1];
  among runs where both finished A-base_on -11.5 [-22.3,-0.1] (n=23). Base reasoning on >> off (+16.6). D1: on the 14
  tasks the 23 rewrites cut DeepSeek-vs-GLM splits (base_on 8.7%->4.3%, base_off 19.0%->4.5%, A 13.6%->0%), pass
  unchanged (+-0.5) -- D1's claim holds on new policies.
  GRADING BUG FOUND: when an expected deliverable is missing and LAB's deterministic matching (only same-extension
  file; keyword overlap) fails, LAB asks claude-sonnet-4-6 to pick the file with temperature=0 -> rejected ("temperature:
  Extra inputs are not permitted") -> deliverable graded as missing. grade.py now patches LAB's scoring module in memory
  (no temperature for Sonnet 4.6; LAB files unchanged) and records each resolved map to <run>/lhr_deliverable_match.json.
  Also: the report's "valid deliverable" counted exact filenames only; it now counts LAB's resolution (exact name kept
  as a second row). scripts/d2_eval.sh rematch regrades only the affected runs (--force, both judges, orig + d1).
  The Phase 1 / D1 gradings may have hit the same LLM-match failure on misnamed deliverables: check before reuse.
- 2026-11-27 Corrected eval (LLM file match fixed; 6 runs regraded): criteria pass base_on 56.2, base_off 39.6, A 28.4,
  C 2.8; A-base_on -27.6 [-38.1,-17.1]; among tasks both finished A-base_on -8.1 [-18.6,+2.5] (n.s., n=23); C-base_off
  -37.2; A-C +25.7 [+15.8,+36.1]. Report fix: valid-deliverable now reads output/<name> as LAB does (4 runs had a second
  copy in a subfolder, one a 52-byte stub, that overwrote the real file in the old check).
  TRUNCATION CONFOUND (free check on these runs): per-turn cap 16,384 tokens. A: 23/40 runs had >=1 truncated turn ->
  9/23 finished, pass 12.9; A runs without truncation: 16/17 finished, pass 46.3 (base_on 56.0). C: 29/40 truncated,
  but C without truncation still 2.5 (content degeneration, not the cap). A's training data has 41 turns > 16K tokens
  (memo write + reasoning) -> the eval cap cuts exactly the turns A learned. DECISION (user): re-run all 4 models with
  a 48K cap (MAXTOK=49152 -> variant both48k; adapter uses min(cap, room left in context)); report both. d2_eval cap
  130 -> 160 (pending approval).
- 2026-11-27 STEP 7 RESULT, 48K cap (variant both48k; PRIMARY -- no truncation artifacts; 16K = robustness check).
  finish: base_on 100, base_off 100, A 87.5, C 55. criteria pass (mean DeepSeek+GLM): base_on 53.8, base_off 47.1,
  A 27.6, C 10.8. Paired: A-base_on -23.7 [-33.9,-13.2], both-finished -19.8 [-30.3,-9.4] (n=33); C-base_off -39.2
  [-49.8,-28.8]; A-C +21.0 [+10.7,+31.6], both-finished +7.6 [-5.9,+19.3] (n=11, n.s.).
  READING: the 16K cap was a real HARNESS confound (A finish 62.5 -> 87.5, C 32.5 -> 55; truncated turns halved) but
  NOT the content gap: A's pass stayed 28.4 -> 27.6; the extra memos it now finishes are weak. The 16K "A ~ base among
  finished" (-8.1, n.s.) was selection (mostly A's good runs finished). Q1 (SFT helps?) = NO for both arms, robust to
  the cap. Q1b: A > C overall (finishing), content difference not resolved.
  Noise: same model, same task, two rounds: per-task |diff| median 9-18 pts (sd 20-33) -> over 40 tasks ~ +-3-5 pts;
  base_off moved +7.5 between rounds. A/C gaps are 3-8x that. Unsupported figures A 16.5/deliverable = one outlier
  (441); median 1. D1 judge splits on the 23 criteria: 16K 10.5% -> 2.3%, 48K 6.9% -> 6.9%, pooled 15/173 (8.7%) ->
  8/174 (4.6%); pass unchanged both rounds -> supporting evidence only (small n).

## 2026-11-28 - D2 diagnostics set up: why did SFT hurt both students?
- scripts/d2_diag.sh + lhr/sft/probe.py. (1) forgetting probe: NLL of base's own successful 48K eval runs (15/mode) under base vs A/C epoch 1/2/final. (2) epoch-1/2 checkpoints on the 4 held-out tasks (T=1.0, same env as Step 6 sanity). (3) A, C, base on/off at T=0.6. New ledger phase d2_diag: 25 (pending approval). Epoch checkpoints expire ~2026-12-03.

## 2026-11-28 - D2 RKLD (on-policy distillation) set up, nothing run yet
- Teacher candidate: Nemotron 3 Ultra 550B-A55B on Tinker (same renderer family as the student; tokenizer identity checked by `d2_rkld.sh tokenizer`). K3 is not on Tinker and Kimi's tokenizer differs; Astra has no logprobs.
- policy_adapter: tinker-ultra256-think/nothink profiles; LHR_TINKER_TRACE_DIR records exact prompt deltas, sampled tokens and sampling logprobs per call (on-policy training data).
- lhr/distill/chains.py (trace -> exact token chains; tests/d2/test_chains.py), ultra_check.py (tokenizer / signal / compare), rkld.py (rollouts via run_batch -> Ultra compute_logprobs -> advantage = teacher_lp - student_lp -> importance_sampling + Adam), scripts/d2_rkld.sh.
- Ledger phases d2_ultra 60, d2_rkld 150 (pending approval). Ultra price 1.80 prefill / 6.225 sample per 1M (50% discount).

## 2026-11-29 - RKLD v1 result + rubric reward added
- v1 (20 steps x 8 rollouts, lr 5e-5, pure reverse KL to Ultra): reverse KL/token 0.267 (steps 0-5) -> 0.149 (11-19), 158/160 finished, Tinker $32. 48K eval on the 40 dev tasks: 0.533 vs base_on 0.523 (+0.010, paired bootstrap 95% CI [-0.053, +0.078]) = tie; SFT arm A was ~-0.24. Ultra on the first 10 tasks: 0.891 vs 0.522.
- grade.py fix 3: a deliverable saved one folder down (output/output/, literal $WORKSPACE_DIR/output/) was matched by name but graded 'file not found'; now pointed at the file. Regraded: 2 RKLD + 1 base_on runs; 9 more in the D2 eval (data/d2/eval/regrade_nested_d2eval.txt).
- rkld.py: --rubric-coef (advantage += coef * (DeepSeek criteria pass fraction - task-group mean), on every sampled token; corrupt deliverable = 0), --judge, --init-from <tag> (weights, fresh optimizer). chains.rubric_reward / group_advantages + tests.

## 2026-11-30 - D2 v2 SFT set up (code only, nothing run): self-distillation + shape-matched K3 + replay
- Why: v1 diagnosis -- not a pipeline bug (render checks 54/54). Off-distribution data: forgetting probe +0.07 NLL after epoch 1 (most damage in the first 4 steps); A copied K3's shape (read all, one giant reasoning turn, whole deliverable at once): 3x base output tokens, ~24x format errors (1.18 vs 0.05/run), then execution fell apart (e.g. invented `bash ls`/`bash cp`, rebuilt the docx from scratch). C (no reasoning) learned only Astra's tool habits. 27 examples / 12 steps = style, not skill.
- Turn-size check on existing runs (pilot tasks, medians): max reasoning per turn base 3.5K chars vs K3 64K; total output base 57K vs K3 151K chars.
- v2 (still plain SFT, different data): S = base think sampled 8x per task (eval env, 48K/turn), best <=3 per task by Sonnet x1 (r1-disputed criteria excluded), threshold 0.75; K = K3 re-run with a teacher-only WORKING METHOD note (one doc per turn + notes file, short turns, section-by-section draft), note swapped out of the training data and runs citing it dropped; KR = K + 40% replay of S. Train lr 0.1 x get_lr, 2 epochs, batch 8, rank 32, checkpoint every step. Gate before LAB: forgetting dNLL <= 0.02, 4/4 held-out finish, errors <= base + 2, output <= 1.5x base. RKLD on the gated checkpoint only if needed.
- Files: configs/d2v2.yaml, lhr/sft/v2.py, lhr/sft/v2_lab.py, scripts/d2v2.sh; outputs data/d2v2/, results/d2v2/, data/d2/tasks_shaped/, ledger phases d2v2_* (caps pending approval). Scale stays at 39 tasks (more tasks = new generation, ~$1.5/task + teachers): decide after the pilot.
- Pilot first (5 tasks, ~$20): does the note actually shrink K3's turns (shape-report), does it keep K3's score, and is shaped K3 closer to the student (base NLL: pilot_K vs pilot_K3orig vs pilot_S)?
