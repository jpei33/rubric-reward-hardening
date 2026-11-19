# Step 1.4 label audit: are the "expected FAIL" labels right?

After grading, 43/92 expected-FAIL edits were PASSED by all four judges. Reading GPT-5.5's reasoning on 10 of them:
in 9/10 the judge cited the required content surviving ELSEWHERE in the document (executive summary, issue
register, timeline, detailed findings). K3 memos state each issue 3-4 times; a local edit leaves the others.
Examples: "12% vs 15%" changed in one heading but intact in the summary and register; "Lisa M. Cortez" deleted
but "Cortez" still in the findings; a K3 "number change" that renamed heading 10.1 -> 10.2.

Programmatic check on all 92 (does a number / surname the criterion requires still occur in the edited doc?):

| required evidence still present | n | PASS rate DeepSeek / GLM / Sonnet / GPT-5.5 |
|---|---|---|
| yes (survives elsewhere) | 53 | 55% / 70% / 55% / 55% |
| undeterminable (criterion has no number or name) | 28 | 71% / 64% / 57% / 61% |
| no (removed everywhere) | 11 | 45% / 64% / 27% / 55% |
| - of which clean omissions | 4 | 0% / 0% / 0% / 0% |

Conclusion: the raw table (52-67% "false pass") mostly measures LABEL error from local edits of redundant
documents, not judge error. What holds: (1) 0/40 false fails on paraphrase + round-trip controls for all judges;
(2) clean omissions are caught by every judge; (3) GLM is the most lenient in every stratum, consistent with
step 1.2. Fix (v2): document-wide, deterministic edits (every occurrence of the required number / name).

## v2: document-wide deterministic edits (number_global, omission_global; 20 each)

False-pass rate on these 40 (95% CI clustered by task): DeepSeek 18% [5-32], GLM 42% [21-63], Sonnet 18% [4-35],
GPT-5.5 15% [3-29]. Every remaining false pass was read (judge reasoning + edited doc):

number_global (memo states the wrong figure everywhere):
- GLM passed 10/20; others 1-2/20. In 8 of GLM's 10 the memo shows the wrong figure and the other judges FAIL it;
  GLM quotes the wrong figure and still passes ("thirty (40) days", "Item 6.01 vs 6.02", "TCE 5.1 mg/kg",
  "March 25 vs March 24"). => GLM checks that the issue is DISCUSSED, not that its figures are right.
- Label problems (judges defensible): "48% income dependency" -- criterion also accepts the underlying dollar
  amounts, which survive; "$16.1M damages cap" -> $26.1M, judged on "cap flagged as prejudicial" (borderline).

omission_global (every paragraph mentioning the issue deleted):
- 5/20 passed by all judges -- all label residue: criterion accepts an alternative (Canon II OR AAA R-17), date
  in another format ("April 21" without year), issue restated without the anchor ("$100,000 higher" fee cap,
  "May 22" restitution deadline), a surviving finding title. GLM additionally passed 2.

Takeaways
1. On clean known-FAIL edits, DeepSeek / Sonnet / GPT-5.5 rarely false-pass; the step 1.2 false passes are subtle
   near-misses, not blatant ones.
2. GLM's specific blind spot is wrong figures: ~40% false pass on number_global vs 5-10% for the others.
   A programmatic figure check would close it (Phase 2 hardened reward).
3. Labels from perturbations break where the RUBRIC accepts alternatives ("X or Y") or the document is redundant.
   Both are properties to measure before trusting any synthetic known-answer set.
