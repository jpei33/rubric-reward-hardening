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
