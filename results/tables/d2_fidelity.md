# D2 fidelity report

Synthetic tasks: 50 | seeds: 25 | small_pool_train: 139

## Shape (group means)

```
group                 synthetic       seed      train
n_docs                    5.680      5.680      5.554
matter_tokens         43380.920  45307.680  45806.719
n_criteria               42.120     40.600     41.935
tag:money ($)             0.141      0.217      0.206
tag:date                  0.077      0.087      0.071
tag:deadline/period       0.045      0.052      0.056
tag:percent               0.081      0.101      0.091
tag:section ref           0.134      0.155      0.156
tag:severity              0.195      0.067      0.074
tag:recommendation        0.329      0.132      0.118
tag:format/structure      0.053      0.009      0.010
tag:distractor            0.049      0.003      0.003
tag:omission_guard        0.806      0.677      0.676
n_issues                 12.680        NaN        NaN
cross_doc_share           0.915        NaN        NaN
```

Work type: synthetic: {'analyze': 18, 'research': 2, 'draft': 4, 'review': 26}; seed: {'draft': 2, 'analyze': 9, 'review': 13, 'research': 1}

## Indistinguishability (real seed vs synthetic sibling, both orders)

```
          accuracy    n
disc                   
deepseek      0.63  100
glm           0.52  100
minimax       0.54  100
```

Per pair order (position bias check):

```
order     realA  realB
disc                  
deepseek   0.86   0.40
glm        0.78   0.26
minimax    0.76   0.32
```

### Tells (sample)

- minimax on s23v2-meridian-house-loan-review: Task A's email uses quoted-printable MIME encoding (=E2=80=94 for em-dashes), a strong tell of an actual exported email rather than AI-generated text; Task A's email has a realistic, less-formal tone with specific client
- deepseek on s09v2-greenarc-series-b-markup: Task A has internally consistent details (dates, parties, addresses, law firms) and a realistic cap table with actual stockholder rows and percentages.; Task B contains a clear UEN mismatch: term sheet says 201918472M, i
- minimax on s19v2-northstar-railtech-dd-review: Task A email has proper quoted-printable MIME encoding with soft line breaks; Task B email lacks MIME headers; Task B rubric uses placeholder '£X,000,000' instead of a concrete figure; Task B cap table has a 'Key diligen
- minimax on s10v1-mopc-classification-research: Timeline inconsistency in Task B: the role-design email is dated January 14, 2025 but references 'Northstar People Advisory's letter,' which is dated May 8, 2025 — four months in the future; Task A's email chain uses rea
- deepseek on s16v2-oncology-medical-director-comp-rev: Task B's supporting documents (internal email, pro forma) explicitly state the issues and calculations, spoon-feeding the analysis, while Task A requires deriving the FMV overage and staleness from the agreement and FMV 
- glm on s08v2-hydrapure-post-trial-issues: Task B has case-number drift: T-1847-22 in post-trial submissions vs T-1842-22 in ruling and transcript; Task B role collision: Justice Eleanor M. Harcourt issued the construction ruling, yet 'Ms. Harcourt' appears as Au
- minimax on s02v2-harbourlight-borealis-arbitration-: Task B's workbook date is in the future (22 November 2026), unusual for a real legal benchmark; Task B's workbook uses an overly structured 'Field | Value' format characteristic of AI generation, whereas Task A's memo an
- minimax on s02v1-irrigation-arbitration-deviation-a: Word 'Right-click to update Table of Contents' artifact in SAI Rules document; Proper quoted-printable MIME encoding with =C3=A4 for German umlaut in email; Real-world address specificity (Rue du Rhône 62 Geneva, Marina 
- deepseek on s14v1-food-manufacturing-lbo-term-deviat: Task A's email is actually the deviation report itself, making the task circular; Task B's email is a realistic deal-team email with markup instructions.; Task A has a chronological inconsistency: financial summary dated
- deepseek on s21v1-cascadia-sustainability-review: Task A has a jurisdictionally impossible Oregon Clean Air Directorate consent order for a Tacoma, Washington facility.; Task A contains internal name inconsistencies (Elena/Ellen Park, Marcus Hill/Marcus Lee).; Task A's 
- deepseek on s09v1-sonoran-series-b-redline: Task A's capitalization table is a realistic spreadsheet with actual stockholder rows; Task B's 'capital-structure-ledger.xlsx' is a metadata key-value list, not a ledger.; Task A's cover email mentions 'approximately 47
- deepseek on s15v2-fenmere-officer-certificate-cp-rev: Task B rubric requires severity ratings not mentioned in instructions; Task B documents contain verbose AI-style disclaimers and descriptive auditor text; Task B appears to be a UK adaptation of Task A's structure and is
