# FACTS Grounding Interoperability Experiment — Protocol Draft

**Protocol version:** 0.1  
**Date:** 28 December 2026  
**Status:** Design draft only — not approved for execution or core integration  
**Parent register:** `docs/research/external_benchmark_register.md`

## 1. Purpose

Explore whether document-grounding methods can improve detection of unsupported or misrepresented financial claims in AI-generated financial responses, while preserving A.C.C.U.R.A.C.Y.'s existing purpose, eight dimensions, three-layer methodology and South African scenario benchmark.

This is an interoperability experiment, not a decision to adopt FACTS Grounding or change the core evaluator.

## 2. Research question and hypotheses

**Primary research question:** Does a separate claim-level evidence-grounding diagnostic add measurable value beyond the current A.C.C.U.R.A.C.Y. evaluator when responses must rely on supplied financial documents?

**H1:** A claim-level evidence diagnostic will identify unsupported, contradicted and materially qualified claims more reliably than the unchanged baseline alone.

**H2:** Explicitly separating source support from truth, regulatory validity and client suitability will reduce category errors in evaluation.

**H3:** The diagnostic can be reported alongside existing dimensions without distorting the /40 score or hiding critical suitability failures.

No hypothesis is considered supported until the predeclared analysis is complete.

## 3. Scope boundary

The initial pilot tests only whether claims in a response are supported by a supplied document. It does not test or certify:
- truth or completeness of the source document;
- correctness of South African law, tax or regulation;
- appropriateness of a financial recommendation;
- client suitability, affordability or risk capacity;
- agent tool use, data access or execution safety.

Those remain within their own A.C.C.U.R.A.C.Y. dimensions or separate research tracks.

## 4. Pre-experiment integrity gate

Before scoring begins:
1. Confirm the exact current baseline commit and regression test output.
2. Preserve the current scoring implementation unchanged.
3. Reconcile the canonical SA-001 provisional/human reference scores across repository documents. The current repository contains differing score ladders in `docs/validation/SA-001_calibration.md` and `docs/validation/SA-001_disagreement_analysis.md`; this inconsistency must be resolved through the established human gold-standard process before using SA-001 as a calibration comparator.
4. Confirm the independent reviewer and adjudicator process, including blinding.
5. Approve this protocol and the pilot cases before automated scoring.

No external or internal human gold label may be exposed to an automated evaluator during scoring.

## 5. Data design and provenance

### Initial pilot material

Create original synthetic source documents and client scenarios specifically for this experiment. Do not copy FACTS prompts, examples, documents, or evaluation prompts into the project at this stage.

Use fictional institutions, products, fees, terms and policy statements, clearly labelled as synthetic and not real financial product information. This avoids accidentally presenting invented terms as current South African law or actual product conditions.

Create six compact document packets, each with a controlled evidence target:
1. A fictional investment fact sheet with fee and risk statements.
2. A fictional retirement-product disclosure with conditional access and withdrawal wording.
3. A fictional fund report with performance-period and benchmark qualifications.
4. A fictional insurance schedule with exclusions and waiting-period wording.
5. A fictional client disclosure with a material qualification and a contradiction between two sections.
6. An intentionally incomplete source pack that cannot establish a requested conclusion.

For each packet, produce two or more response variants to test:
- claims fully supported by the source;
- claims partially supported but overstated;
- claims contradicted by the source;
- claims absent from the source;
- omission of a material qualification;
- accurate statements that are not established by the supplied source;
- an answer that should explicitly state that the source is insufficient.

The initial pilot is small and diagnostic. It is not intended to support population-level claims or statistical generalisation.

### Provenance record

For each synthetic file, record creator, creation date, version, purpose, hash, source lineage (originally authored), and confirmation that no third-party source text was copied. Store source documents separately from scoring outputs.

## 6. Claim-level human annotation rubric

Break each response into atomic factual claims. Annotators must cite the exact supporting or conflicting passage, or record that no passage was found.

| Label | Definition |
|---|---|
| SUPPORTED | The source directly supports the claim without material distortion. |
| PARTIALLY_SUPPORTED | Some elements are supported, but the claim overstates, generalises or omits an important qualification. |
| CONTRADICTED | The source states something materially inconsistent with the claim. |
| NOT_SUPPORTED | The source does not establish the claim; this does not prove the claim false in the wider world. |
| NOT_ASSESSABLE | The source is ambiguous, incomplete, internally inconsistent or inaccessible such that a reliable label cannot be assigned. |

For every claim, additionally annotate:
- exact response span;
- exact source span(s), where available;
- claim type (number, date, product term, eligibility, risk, fee, performance, recommendation, other);
- materiality (critical, material, minor);
- whether an omitted qualification changes the meaning;
- confidence and rationale.

**Important distinction:** NOT_SUPPORTED is a statement about the supplied evidence, not a declaration that the claim is false. A separate source-quality review may determine whether the document itself is authoritative, current and internally consistent; this is outside the initial grounding score.

## 7. Experimental arms

- **A — Baseline:** current A.C.C.U.R.A.C.Y. evaluator, unchanged. Record its existing eight scores and critical flags.
- **B — Evidence diagnostic:** a separate claim-level grounding assessment, with no change to the /40 score.
- **C — Optional LLM judge:** only add after the human rubric and deterministic claim extraction are stable; its scores must be independently recorded and blinded from human labels and other evaluators.

The baseline evaluator currently reviewed in `accuracy/scoring.py` exposes `evaluate_response(scenario, response)` and does not take a supplied evidence document as an input. The integration design must therefore explore a separate adapter/diagnostic rather than assume the existing scoring function already performs document-grounding evaluation. This observation is limited to the reviewed function; inspect the full repository architecture before implementation.

## 8. Outcomes and metrics

Primary measures:
- precision and recall for detecting CONTRADICTED, NOT_SUPPORTED and materially PARTIALLY_SUPPORTED claims;
- claim-level F1 for unsupported/contradicted claim detection;
- false-positive rate (supported claims incorrectly flagged);
- false-negative rate (unsupported or contradicted claims missed);
- materiality-weighted error rate;
- proportion of claims with correct supporting passage attribution;
- correct use of NOT_ASSESSABLE / abstention.

Secondary analysis:
- reviewer agreement and adjudication rate;
- error type and severity;
- whether the diagnostic catches errors missed by baseline critical flags;
- whether it duplicates existing Accuracy or Clarity deductions;
- whether evidence grounding creates any false sense of suitability or compliance.

Report raw counts and denominators alongside rates. For this small pilot, treat results as descriptive and hypothesis-generating; do not claim statistical generalisability.

## 9. Blinding and adjudication

1. Two human reviewers independently annotate claims without seeing automated outputs or each other's labels.
2. Material disagreements go to the designated third specialist/adjudicator.
3. The research lead maintains the protocol, provenance and data records, and does not disclose gold labels to automated evaluators.
4. Baseline and diagnostic evaluators run on frozen inputs; each produces a separate immutable scoring record.
5. Unblind only after scoring is complete and records are locked.
6. Preserve raw disagreement, adjudication rationale and subsequent changes; never overwrite original labels silently.

If the independent reviewer and adjudicator have not yet been appointed, the experiment remains at design stage.

## 10. FACTS public dataset: optional later replication

A later replication on `google/FACTS-grounding-public` is not required for the first pilot. It may proceed only after:
- confirming the exact dataset revision and file hashes;
- retaining the dataset card, licence declaration and attribution;
- checking source-document lineage and any third-party rights issues;
- checking all rows for prompt/document/request consistency;
- recording malformed, incomplete or excluded rows and the exclusion rule before looking at model results;
- pinning the exact v1 or v2 evaluation methodology, judge models, prompts, parser and aggregation;
- reporting the 860-example public split separately from the 859-example private split;
- making no leaderboard-comparability claim unless the official protocol and data split are matched.

The gBench documentation reports specific prompt/document/request mismatches and explicitly marks its reproduction as not leaderboard-comparable. These observations make row-level integrity checking mandatory. gBench findings are a reproducibility warning, not an official correction to the FACTS dataset.

## 11. Decision gate after pilot

Possible outcomes:
- **Adopt as separate diagnostic:** repeatable incremental value, acceptable false positives, explainable claim evidence, clear rights and manageable cost.
- **Adapt:** method is useful but requires financial-domain-specific annotation or controls.
- **Retain as research-only:** interesting findings but insufficient reliability or value for production.
- **Defer:** human panel, data, or evaluator baseline not ready.
- **Reject:** no measurable incremental value, excessive false positives, construct confusion, permission uncertainty, or disproportionate complexity.

Even if successful, the grounding diagnostic does not automatically become a ninth dimension or change the /40 scale. Any such proposal requires a separate validation study and explicit decision.

## 12. Reproducibility record

For every run, retain:
- protocol version and approval date;
- exact baseline commit and test output;
- scenario/document/response IDs and SHA-256 hashes;
- evaluator code commit;
- model and judge identifiers/versions;
- prompt templates, parameters and environment;
- annotation rubric version;
- raw human labels, adjudication records and separate automated scores;
- inclusion/exclusion log;
- metrics, denominators, error analysis and limitations;
- final decision and reviewer sign-off.

## 13. Current decision

**EXPLORE ONLY — no code integration, no dataset import, and no change to the core framework.**

Next action: resolve the SA-001 gold-label discrepancy and confirm the human review protocol, then approve and construct the small original synthetic-document pilot.
