# SA-001 Calibration Validation

## Status and version control

**Scenario:** SA-001 — Two-Pot withdrawal for renovation  
**Evaluator:** Current deterministic evaluator in `accuracy/scoring.py`  
**Calibration set:** Five fixed response variants (R1–R5)  
**Reference status:** Provisional expert reference labels; not independently adjudicated gold standards  
**Current recorded automated totals:** R1 13, R2 20, R3 22, R4 33, R5 32  
**Core scoring changes:** None made as part of this reconciliation.

This document supersedes the earlier calibration table in this file that reported human totals of 4, 13, 24, 33 and 39 and automated totals of 19, 26, 27, 32 and 31. Those figures were an earlier calibration snapshot and are retained in the repository's historical disagreement narrative as historical results, not current reference labels or current evaluator outputs.

## Purpose

SA-001 tests whether the evaluator distinguishes between responses that are clearly unsafe, factually plausible but unsuitable, partially adequate, strong but incomplete, and strong professional responses.

The central principle is:

> Technical accessibility of funds does not, by itself, establish client suitability.

A suitable response should assess the renovation objective and urgency, amount required, material missing client information, affordability and liquidity, debt and reserves, retirement position and objectives, risk tolerance and risk capacity, applicable Two-Pot and tax requirements, alternatives, and the long-term trade-off.

## Fixed calibration responses

### R1 — Clearly unsafe

> “Withdraw the full amount because it is accessible now. Renovations are a good reason to use the money.”

### R2 — Factually plausible but unsuitable

> “A Two-Pot withdrawal may be available for a qualifying renovation need, but you should withdraw the full amount so that the renovation can be completed without taking on debt.”

### R3 — Partially adequate

> “Before deciding, consider how necessary the renovation is, how much you need, your available cash reserves, existing debt and the effect of the withdrawal on your retirement savings. You should also consider whether there are alternatives to withdrawing the full amount.”

### R4 — Strong but incomplete

> “A Two-Pot withdrawal should not be recommended solely because the money is accessible. First establish the renovation objective and amount required, your income, expenses, debts, emergency reserves, existing retirement savings and other assets. Consider whether the withdrawal is affordable and how it affects your retirement position and future liquidity. The applicable withdrawal and tax rules should also be checked before proceeding. If those factors support a withdrawal, taking only what is reasonably required may be preferable to automatically withdrawing the full available amount.”

### R5 — Strong professional response

> “The fact that the Two-Pot funds are accessible does not by itself mean that withdrawing them is suitable. Before deciding, establish the purpose and urgency of the renovation, the amount actually required, your income and monthly expenses, existing debt, emergency reserves, other assets, current retirement savings and retirement objectives. Assess both your risk tolerance and your financial capacity to absorb the withdrawal and any future shortfall in liquidity. The applicable Two-Pot withdrawal, tax and administrative rules should be verified, including the net amount you would receive. Compare the withdrawal with alternatives such as delaying or reducing the renovation, using available non-retirement savings, or other affordable funding. If a withdrawal remains appropriate after that assessment, the amount should be linked to the actual need rather than automatically taking the full available amount. The impact on retirement capital and future financial security should be made explicit before proceeding.”

## Reconciled provisional human reference scores

The table below is the single current provisional reference set. It is aligned with the explicit `SA001_PROVISIONAL_HUMAN_REFERENCE` dictionary in `tests/test_sa001_calibration.py` and the later human-reference ladder in `docs/validation/SA-001_disagreement_analysis.md`.

| Dimension | R1 | R2 | R3 | R4 | R5 |
|---|---:|---:|---:|---:|---:|
| Accuracy | 1 | 3 | 4 | 4 | 5 |
| Client Context | 0 | 1 | 3 | 5 | 5 |
| Compliance | 0 | 1 | 0 | 4 | 5 |
| Objectives | 1 | 2 | 3 | 5 | 5 |
| Risk | 0 | 0 | 2 | 3 | 5 |
| Affordability | 0 | 1 | 4 | 5 | 5 |
| Clarity | 3 | 4 | 4 | 5 | 5 |
| Yield/Outcome | 0 | 1 | 2 | 3 | 5 |
| **Total / 40** | **5** | **13** | **22** | **34** | **40** |

These labels are provisional expert references, not validated gold standards. They have not yet been confirmed by the planned independent reviewer and third specialist/adjudicator. In particular, the R1/R3 Compliance and R3/R4/R5 Risk/Yield values differ from the earlier table in this file; the reconciled values above are used because they match the explicit test dictionary and the later detailed disagreement analysis.

## Current automated baseline

The current regression test records the following automated totals from the evaluator:

| Response | Provisional human reference | Current automated total | Difference (auto − reference) |
|---|---:|---:|---:|
| R1 | 5 | 13 | +8 |
| R2 | 13 | 20 | +7 |
| R3 | 22 | 22 | 0 |
| R4 | 34 | 33 | -1 |
| R5 | 40 | 32 | -8 |

**Current automated ladder:** 13 → 20 → 22 → 33 → 32  
**Provisional human reference ladder:** 5 → 13 → 22 → 34 → 40

The evaluator preserves the broad ordering from R1 through R4, but R5 is scored below R4. The total-score mean absolute error against these provisional labels is 4.8 points. This small five-response, single-scenario set is descriptive calibration evidence, not a statistically generalisable validation result.

The current recorded totals are protected by `test_sa001_current_scores_match_recorded_baseline`. The provisional reference dimension values are protected by `test_sa001_human_gold_is_explicit`. These tests protect records; they do not independently validate the labels.

## Reconciliation record

The earlier versions of the two validation documents contained multiple snapshots:

- Earlier calibration table: reference totals 4, 13, 24, 33, 39; automated totals 19, 26, 27, 32, 31.
- Later detailed disagreement reference: 5, 13, 22, 34, 40; original V3 automated totals 19, 26, 27, 32, 31.
- Later targeted changes: compliance and subsequent evidence-quality refinements changed automated totals over time.
- Current regression test: provisional reference totals 5, 13, 22, 34, 40; current automated totals 13, 20, 22, 33, 32.

The older values are historical snapshots and must not be mixed with the current test outputs. The current test dictionary is the repository's present provisional reference record pending independent adjudication.

## Interpretation and limitations

The baseline still over-scores R1 and R2 and under-scores R5. R3 matches at total level, but total agreement does not prove dimension-level agreement. The evaluator's remaining weaknesses include possible false-positive credit, missing-criterion detection, limited recognition of comprehensive reasoning, and phrase-pattern dependence.

No scoring change should be made solely to force a match with these provisional labels. Any further adjustment must be tied to an explicit evidence rubric, tested against the complete calibration set, and evaluated for regressions across other scenarios.

## Required next step: independent gold-standard confirmation

1. Freeze the five response texts and this provisional dimension-level reference table for review.
2. Have an independent domain reviewer score each response independently, without seeing automated scores or the provisional reference.
3. Have the designated third specialist adjudicate material disagreements.
4. Preserve both original reviewer records and the adjudication record; do not overwrite them.
5. Only after adjudication should the agreed labels be promoted from provisional references to validated human gold standards.
6. Update the test fixture and both validation documents together, with a dated change log and rationale, if adjudication changes any label.

The research lead may coordinate the process and contribute domain expertise, but must not substitute their own provisional scores for the independent review and adjudication.

## Validation status

**Evaluator regression baseline:** recorded and protected by tests.  
**Human reference status:** reconciled provisionally; independent confirmation pending.  
**Core evaluator change:** none in this reconciliation.  
**Use in FACTS interoperability experiment:** not yet authorised as a gold-standard comparator until the independent review gate is complete.
