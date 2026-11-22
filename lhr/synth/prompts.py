"""Prompts for D2 task generation (Step 1.2). Generation runs backward from known answers: spec + planted issues
first, then documents written to contain each issue's evidence verbatim, then instruction + rubric from the issue list."""

SPEC = """You design realistic practice matters for a benchmark that tests AI agents doing legal work. Below is a SEED task
from the benchmark: its instructions, its documents (names, sizes, opening excerpts) and its full grading rubric. The
rubric reveals the issues the seed's documents were built to contain.

Design a NEW matter that keeps the seed's structure but none of its content:
- Same practice area, task type and deliverable type; the same kind of work product.
- About {n_issues} planted issues of the same kinds as the seed's (same mix of: factual inconsistencies between
  documents, figures that do not reconcile, missing items, wrong dates/parties/signatories, clauses that breach a rule
  or standard, risk-rating judgments). Include {n_distractors} distractors: things that look like problems but are not,
  so an agent that over-flags is penalised. Include at least two issues that need facts from two documents.
- Entirely new parties, people, figures, dates and facts; a different jurisdiction or forum where the task allows.
  All entities are fictional. Never reuse a name, number or distinctive phrase from the seed.
- {n_docs} documents. Total length about {target_tokens} tokens (the seed is longer; keep the same document roles but
  compact them). Formats: docx (prose/agreements/memos), xlsx (schedules, ledgers, calculations), eml (emails).
- Each issue has an exact EVIDENCE QUOTE: one or two sentences (or a table row written as one line) that will be
  placed verbatim in the named document. The quote must state the problematic fact plainly but must NOT say that it is
  a problem. The finding must be derivable from the documents alone, not from outside legal knowledge -- except where
  the issue is that a clause breaches a rule/standard that one of the documents (or the instructions) states.

Return ONLY a JSON object:
{{"title": str, "slug": "kebab-case-short-name", "work_type": "{work_type}", "tags": [str],
  "matter_summary": "3-6 sentences", "jurisdiction": str,
  "parties": [{{"name": str, "role": str}}], "key_facts": [str],   // canonical figures/dates every document must agree with (except where an issue plants a conflict)
  "deliverable_filename": "kebab-case.docx",
  "documents": [{{"filename": "kebab-case.docx|.xlsx|.eml", "format": "docx|xlsx|eml", "role": str, "target_tokens": int}}],
  "issues": [{{"id": "ISSUE_001", "document": filename, "evidence_quote": str,
              "second_document": filename or null, "second_evidence_quote": str or null,
              "expected_finding": str, "severity": "Critical|High|Medium|Low", "remedy": str, "authority": str or null}}],
  "distractors": [{{"id": "DISTRACTOR_001", "document": filename, "evidence_quote": str, "why_not_an_issue": str}}]}}

=== SEED TASK ===
Title: {seed_title}
Instructions:
{seed_instructions}

Documents:
{seed_docs}

Rubric ({n_criteria} criteria):
{seed_criteria}
"""

DOC = """You are drafting one document for a realistic legal practice matter. Write it as the real document would read
(an executed agreement, a certificate, a schedule, an email thread...), with plausible boilerplate, defined terms,
numbering and signature blocks where appropriate.

Hard requirements:
1. Include EVERY quote listed under PLANTED TEXT exactly as written (verbatim, same punctuation and numbers), each once,
   in a natural place. Do not flag, highlight, comment on or hint at them.
2. Agree with the matter's key facts everywhere else. Do not introduce other errors or inconsistencies.
3. Length: about {target_words} words, and NEVER more than {max_words} words. Keep it compact: real-looking
   but no filler (do not pad with long boilerplate, repeated recitals or extra schedules).
4. Format: {fmt_rule}

Return ONLY a JSON object: {json_shape}

=== MATTER ===
{matter}

=== THIS DOCUMENT ===
{document}

=== PLANTED TEXT (verbatim) ===
{planted}
"""

DOC_FORMAT = {
    "docx": ("GitHub-flavoured Markdown (headings, numbered sections, tables allowed); it is converted to .docx.",
             '{"content": "<markdown>"}'),
    "eml": ("a raw email file: From/To/Cc/Date/Subject headers, a blank line, then the body (earlier messages in the "
            "thread may be quoted below).", '{"content": "<raw email text>"}'),
    "xlsx": ("a workbook. Cells are strings or numbers; put each planted quote in a single cell (a notes column is fine) "
             "or make it a row whose cells joined by \" | \" equal the quote.",
             '{"sheets": [{"name": str, "rows": [[cell, ...], ...]}]}'),
}

RUBRIC = """You write the task instructions and the grading rubric for a legal practice matter. The matter, its planted
issues (the answer key) and distractors are below, along with the SEED task's instructions and rubric as a style
reference. Write in the same style and at the same granularity as the seed.

INSTRUCTIONS: in a supervising partner's voice, like the seed's (similar length and specificity). Do not mention or
hint at any planted issue. End with the line: Output: `{deliverable}`

RUBRIC: about {n_criteria} criteria. For each issue, criteria of the kinds the seed uses (identifies the issue; cites
the provision/document; notes the cross-document fact; recommends the remedy; severity where the seed rates
severity). Distractor criteria where the seed has them, written so over-flagging fails. Global criteria (format,
severity on each issue, remedies, citations) where the seed has them.
Each criterion: {{"id": "C-001", "title": "ISSUE_001: <short>" (or "DISTRACTOR_001: ..." or a plain global title),
"issue_id": "ISSUE_001" | "DISTRACTOR_001" | null, "match_criteria": "PASS if ... FAIL if ..."}}.
Every figure, date, name or section number in a criterion must appear in the matter's evidence quotes or key facts.

Authoring checklist (from an audit of criteria that LLM judges disagreed on -- follow every point):
1. Scope: for "each / every / at least N", say which items are in scope and the exact FAIL threshold ("two or more").
2. Specificity: say which details in the PASS clause are REQUIRED vs illustrative, and give tolerances for figures.
3. Strength: say whether hedged conclusions ("may", "possibly") count, and name near-miss terms that do NOT count.
4. Adjacency: say whether an implicit treatment counts (a silent fix, a rating inherited from a broader issue, a
   different framing of the same problem).
5. Omission: every rating / negative / distractor criterion needs a FAIL-on-omission clause.
6. Rules: when a criterion encodes an external rule, quote it.

Return ONLY a JSON object: {{"instructions": str, "criteria": [...]}}

=== MATTER (answer key) ===
{matter}

=== SEED INSTRUCTIONS (style reference) ===
{seed_instructions}

=== SEED RUBRIC (style reference; do not copy content) ===
{seed_criteria}
"""
