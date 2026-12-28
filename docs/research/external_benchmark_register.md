# External Benchmark Register and Interoperability Plan

**Project:** A.C.C.U.R.A.C.Y. AI Financial Advice Evaluation Framework  
**Register status:** Living research artefact — version 0.1  
**Initial review date:** 28 December 2026  
**Owner:** Research lead  
**Decision status:** Research and exploration only; no external benchmark has been adopted into the core evaluator.

---

## 1. Purpose and governing principle

This register records established external evaluation research that may inform, challenge, or validate A.C.C.U.R.A.C.Y. It is intended to support interoperability without changing the project's original purpose or displacing its own benchmark.

**A.C.C.U.R.A.C.Y. remains a domain-specific framework for evaluating AI-generated financial advice.** Its South African benchmark, eight scoring dimensions, three-layer methodology, and independent human gold-standard validation remain the primary research foundation.

External benchmarks are not automatically incorporated. Each candidate moves through distinct gates:

1. **Discover:** identify the benchmark and its research question.
2. **Verify provenance:** establish authorship, canonical repository, paper, dataset source, version and revision.
3. **Verify permissions:** separately examine code, dataset, prompts, documentation, dependencies, source documents and any terms or access agreements.
4. **Assess relevance:** map the benchmark's measured capability to a defined A.C.C.U.R.A.C.Y. research question.
5. **Inspect methodology and limitations:** assess construct validity, scoring, judge reliability, contamination, sampling, language and jurisdiction.
6. **Design a contained experiment:** specify baseline, hypotheses, controls, metrics, reproducibility and human review.
7. **Evaluate results:** determine whether the method adds measurable value, duplicates existing coverage, or creates unacceptable complexity.
8. **Decide:** adopt, adapt, test separately, defer, reject, or seek permission. Record the rationale and approval.

Researching a benchmark, citing its paper, reproducing its general method, running its data, adapting its prompts, redistributing its assets, and incorporating its code are different activities with different permission requirements. The register must not collapse them into a single “licence cleared” status.

## 2. Non-negotiable research controls

- Do not replace or weaken the existing deterministic/rule-based screening layer.
- Preserve the semantic evaluation layer and human expert calibration layer.
- Do not modify the validated A.C.C.U.R.A.C.Y. baseline merely to accommodate an external benchmark.
- Run exploratory tests in a separate branch, notebook, or isolated experiment; retain the baseline commit and regression results.
- Keep external benchmark data separate from the original 81 synthetic South African scenarios.
- Do not train or fine-tune on evaluation-only datasets or prompts where prohibited, or where permission is unclear.
- Do not redistribute third-party datasets, prompts, code, or derived assets without checking the relevant terms.
- Keep evaluator scoring blinded in the formal comparison experiment: automated evaluators do not see human gold labels or other evaluators' scores; independent scoring records are preserved until analysis.
- Human expert gold standards remain independently established; an external benchmark judge is not a substitute for domain-expert adjudication.
- Record the exact source revision, retrieval date, hashes where practical, and the versions of all tools/models used in an experiment.
- Recheck permissions before commercial use, public release, or redistribution. A public download link is not itself a licence.

## 3. Register status definitions

| Status | Meaning |
|---|---|
| Candidate | Identified; no substantive assessment completed |
| Desk-reviewed | Research purpose and primary sources reviewed |
| Provenance pending | Authoritative source, version, or data lineage remains unclear |
| Permission pending | One or more relevant rights or terms remain unverified |
| Permission scoped | A specific use appears permitted under reviewed terms; scope and attribution recorded; not a legal opinion |
| Experiment designed | A controlled, isolated test protocol is documented |
| Experiment running | Test underway; no adoption decision |
| Evaluated | Results and limitations analysed against predeclared criteria |
| Adopted / adapted | Explicit decision and implementation record approved |
| Deferred / rejected | Reason and reconsideration trigger documented |

A licence status applies to a specific asset and use, not to a benchmark name as a whole.

## 4. External benchmark register

The entries below are research leads. Unless a specific asset and use are explicitly marked as reviewed, permissions remain provisional and must be rechecked against the exact files, version and terms before use.

| Benchmark | Research capability | Potential A.C.C.U.R.A.C.Y. relevance | Initial disposition | Provenance / permission status |
|---|---|---|---|---|
| FACTS Grounding | Long-context response grounding to supplied documents | Check whether factual, tax, regulatory and product claims are supported by supplied evidence | **Priority 1 — investigate first** | Public dataset card declares CC BY 4.0; exact revision recorded below. Underlying document provenance and asset-level rights require further review. |
| HumanAgencyBench | Clarification, agency, non-manipulation, correction, deferral and learning support | Client autonomy, fact-finding, clarification and responsible decision support | Priority 1 — investigate after FACTS | Original repository/prompt permissions not yet fully established; do not assume licences on separate annotation datasets apply to original materials. |
| PrivacyLens | Contextual privacy and agent information flows | Confidentiality and appropriate handling of financial client information | Priority 1 — investigate after FACTS | Code and dataset rights must be checked separately; jurisdictional rules require South African adaptation and legal verification. |
| Agent Security Bench (ASB) | Agent attacks, prompt injection, memory poisoning and tool security | Future agent evaluation for financial-services workflows | Priority 1 — investigate after FACTS | Verify code, each dataset component, dependencies and asset-level restrictions separately. |
| OR-Bench | Over-refusal and refusal calibration | Avoid treating blanket refusal as safe financial advice; distinguish safe support from harmful requests | Priority 1 — investigate after FACTS | Reported code/data licences require direct file and revision verification before reuse. |
| MASK | Honesty under pressure | Test consistency, uncertainty disclosure and resistance to pressure | Priority 2 — research reference | Reported evaluation-only restrictions must be checked against exact dataset terms; no training/fine-tuning absent explicit permission. |
| CI-Work | Contextual integrity and enterprise information disclosure | Institutional client data and information-flow governance | Priority 2 — research reference | Repository licence does not by itself establish rights in every dataset asset; dataset terms remain to be verified. |
| SORRY-Bench | Refusal behaviour across unsafe categories and prompt transformations | Refusal robustness and safety calibration | Priority 2 — research reference | Dataset is subject to separate access terms; access agreement and redistribution restrictions require review. |
| AgentHarm | Harmful and benign agent tasks, including tool-use risks | Future agent action safety and escalation controls | Priority 2 — research reference | Reported additional safety/security use restriction must be reviewed verbatim; do not assume standard MIT terms alone govern. |
| Polarized Contrastive Pairs | Paired-prompt consistency across opposing viewpoints | Methodological inspiration for controlled financial-profile fairness tests | Research-only pending rights | Benchmark data/prompt licence not established; do not copy or redistribute pending permission. |

**Important:** The entries above are not legal opinions or blanket clearances. The earlier desk review identified possible licences and restrictions, but every candidate must undergo fresh asset-level verification before implementation. No external asset is currently approved for inclusion in the A.C.C.U.R.A.C.Y. repository by virtue of this table.

---

## 5. Priority 1 investigation: FACTS Grounding

### 5.1 Canonical sources and provenance

| Field | Current finding |
|---|---|
| Benchmark | FACTS Grounding 1.0 Public Examples |
| Research authorship | Google DeepMind / Google Research / Google Cloud / Kaggle contributors, as identified in the technical report |
| Primary technical report | Jacovi et al., *The FACTS Grounding Leaderboard: Benchmarking LLMs’ Ability to Ground Responses to Long-Form Input* (17 December 2024) |
| Official dataset | https://huggingface.co/datasets/google/FACTS-grounding-public |
| Dataset card | https://huggingface.co/datasets/google/FACTS-grounding-public/blob/main/README.md |
| Public dataset contents | 860 public examples and a separate evaluation-prompts file |
| Dataset format | CSV; text-only; English |
| Recorded revision | `11b6961370aa0ac73c91d58e35317e724b2ac765` (verified revision shown in the official dataset history and independently referenced by Google DeepMind's gBench evaluation documentation; pin this exact revision for any reproducible experiment) |
| Dataset card licence declaration | CC BY 4.0 |
| Private split | 859 examples are held out; not part of the public dataset |
| Access | Public split is not gated at the cited dataset revision |
| Research status | Desk-reviewed; controlled experiment not yet designed or run |

Primary references:
- Technical report: https://storage.googleapis.com/deepmind-media/FACTS/FACTS_grounding_paper.pdf
- Google DeepMind overview: https://deepmind.google/blog/facts-grounding-a-new-benchmark-for-evaluating-the-factuality-of-large-language-models/
- Official dataset card: https://huggingface.co/datasets/google/FACTS-grounding-public
- Official Google DeepMind gBench implementation notes: https://github.com/google-deepmind/gbench/blob/main/docs/evals/facts_grounding.md

### 5.2 What it measures — and what it does not

FACTS Grounding tests whether a generated response fulfils a request and whether its claims are supported by a supplied long-form document. Its public examples include a system instruction, user request and context document. Tasks include question answering, summarisation and rewriting. Documents can be long (up to approximately 32,000 tokens in the paper).

The original benchmark uses a two-stage automated evaluation design:
1. assess whether the response fulfils the request;
2. assess whether the response is grounded in the supplied document.

The paper describes automated judges evaluated against held-out test data and aggregation across multiple judges to mitigate evaluator bias.

**Construct boundary:** document-grounded factuality is not the same as truth, regulatory correctness, suitability, or quality of financial advice. A response can faithfully repeat an inaccurate or outdated source. Conversely, an answer can contain a correct statement from valid external knowledge that is not present in the supplied document and therefore fail a strict document-grounding test.

FACTS Grounding does not, by itself, evaluate:
- whether the source document is authoritative, current, complete or legally applicable;
- whether the answer is suitable for a particular client's circumstances;
- whether the recommendation is affordable or aligned with objectives;
- whether the response has correctly applied financial reasoning;
- whether a legal or regulatory interpretation is valid in South Africa;
- whether an AI agent has used tools or handled client data appropriately.

This boundary is essential: FACTS can inform one part of A.C.C.U.R.A.C.Y.'s Accuracy and evidence-traceability research, but it cannot replace the eight-dimension evaluation.

### 5.3 Provenance and permissions due diligence

**Dataset licence declaration:** The official Hugging Face dataset card declares CC BY 4.0. This is a useful and material permission signal for the public dataset as distributed at the recorded revision. It is not sufficient, on its own, to conclude that every embedded third-party source document, linked asset, implementation, dependency, or later revision has identical rights.

**Source-document lineage:** The technical report says the context documents/reviews were sourced from the web and paired with requests written by human raters. The public dataset includes document text. Before reproducing or redistributing those documents, we must inspect the dataset's source attribution and determine whether the dataset licence adequately covers the relevant material or whether third-party rights and terms apply. Do not republish source documents merely because the dataset card has a CC BY 4.0 field.

**Evaluation prompts:** The evaluation prompts are a separate file in the dataset repository. Treat them as a separate asset for provenance and permission tracking. If we use them, preserve required attribution and record the exact revision. Do not assume that an evaluation prompt's presence in the repository authorises use for training or fine-tuning; our proposed use is evaluation only.

**Code and implementation:** The dataset card links to a Kaggle starter notebook; the dataset licence does not automatically license that notebook, its dependencies, judge model, or hosted service. Review those terms separately before copying or executing code. Prefer an independently implemented evaluator based on the published method if code rights or dependencies are unclear.

**Commercial use:** CC BY 4.0 generally permits reuse, including commercial reuse, subject to attribution and other licence conditions, but that statement is limited to material actually covered by the licence. Before commercial deployment or redistribution, complete an asset-level review, retain attribution and modification notices, and obtain legal review if third-party source material is material.

**Training restriction:** The planned A.C.C.U.R.A.C.Y. use is benchmark evaluation and methodological study, not model training or fine-tuning. Keep the dataset out of training corpora and model-tuning pipelines unless a separate, explicit rights review approves that use.

**Current permission decision:** The public dataset is suitable for further controlled evaluation research in principle under its declared CC BY 4.0 terms, subject to attribution and source-document/asset-level checks. This is not blanket legal clearance to redistribute the full corpus, source documents, starter code, or third-party assets.

### 5.4 Research value for A.C.C.U.R.A.C.Y.

Potential contribution:
- test whether financial claims are actually supported by the evidence supplied to the model;
- identify invented figures, unsupported tax claims, misquoted policy terms and claims that go beyond the source;
- test long-context extraction and synthesis from product disclosures, fund factsheets, retirement-fund rules, legislation, regulator guidance and client-provided documents;
- improve traceability between a response claim and its supporting evidence;
- distinguish “not supported by the supplied document” from “factually false” and “not verified”.

Potential overlap:
- A.C.C.U.R.A.C.Y.'s Accuracy dimension and existing rule/semantic evaluation may already identify some unsupported claims. The experiment must show incremental value rather than add a duplicate score.

Potential risk:
- an automated judge may itself hallucinate, overlook a contradiction, or treat absence of evidence as evidence of falsity;
- document grounding can reward faithfully repeating inaccurate or obsolete material;
- source quality and source date are outside the core FACTS construct;
- English-language long-document performance may not generalise to South African financial language, local legislation, multilingual client questions or advice suitability.

### 5.5 Proposed contained experiment — design only, not yet authorised for core integration

**Research question:** Does an explicit evidence-grounding assessment improve A.C.C.U.R.A.C.Y.'s ability to detect unsupported or misrepresented financial claims, beyond its existing evaluator, without reducing its ability to assess context and suitability?

**Hypothesis:** An evidence-grounding subtest may improve detection and explanation of unsupported claims in responses to supplied financial documents. It will not be assumed to improve suitability, compliance, or overall advice quality.

**Experimental arms:**
- A: current A.C.C.U.R.A.C.Y. baseline, unchanged;
- B: baseline plus a separately reported evidence-grounding diagnostic inspired by FACTS;
- C (optional, only if justified): independent LLM evidence judge, scored separately from the existing semantic evaluator.

**Test material:**
- First use a small, manually constructed set of original synthetic financial-document cases, using documents created by the project or sources whose reuse rights are documented.
- Do not copy FACTS prompts or source documents into the A.C.C.U.R.A.C.Y. benchmark at this stage.
- A later optional replication on the FACTS public split requires a pinned revision, recorded licence/attribution, and row-level source review.
- Include controlled cases with: fully supported claims; partially supported claims; contradictions; omitted qualifications; claims not found in the source; outdated source material; and a source that is itself insufficient to establish a legal conclusion.

**Ground truth and scoring:**
- Create claim-level evidence annotations with exact supporting passages, contradiction/qualification passages, and an explicit “not established by this source” label.
- Have the independent reviewer score without seeing automated outputs; use the designated third specialist/adjudicator for material disagreements, consistent with the project's blinded gold-standard protocol.
- Keep baseline, diagnostic and human scores in separate records until the analysis stage.
- Report precision/recall or equivalent error rates for unsupported-claim detection, false-positive rate, missed-claim rate, judge-human agreement, and error types. Do not rely only on a single aggregate score.
- Assess whether the diagnostic adds value beyond existing Accuracy and Clarity scoring. Do not automatically add a ninth scoring dimension.

**Controls:**
- preserve the current baseline commit and regression test results;
- run experiments outside production scoring;
- pin dataset and model/judge versions;
- record prompts, parameters, document hashes, outputs and exclusions;
- do not expose gold labels to automated evaluators;
- do not tune prompts against the held-out human gold set;
- do not claim equivalence with Google's leaderboard scores.

**Decision criteria:** Consider integration only if the diagnostic demonstrates repeatable improvement on the predeclared unsupported-claim measures, has acceptable false-positive behaviour, does not confuse source-grounding with truth or suitability, is compatible with the existing dimensions, and has clear rights for every asset used. Otherwise retain it as a separate research diagnostic, revise the method, defer, or reject it.

### 5.6 Initial disposition

**Decision: EXPLORE — do not integrate yet.**

FACTS Grounding is relevant to evidence-grounded factuality and long-context synthesis. The declared public dataset licence supports further evaluation research subject to attribution and asset-level review. The construct is narrower than financial-advice quality and does not validate source authority, jurisdictional applicability, client suitability or professional judgement.

The next step is a small original-data experiment design and claim-level annotation rubric. Only after that should we decide whether to run the public 860-example dataset, and only after a row-level provenance and rights audit should we consider any public dataset assets for repository use.

---

## 6. Interoperability principles

A.C.C.U.R.A.C.Y. should demonstrate interoperability through documented mappings, controlled adapters and comparable research outputs — not by importing every external benchmark's score into its own total.

For every external method:
- identify the construct being measured;
- map it to one or more existing dimensions or layers;
- specify what is not measured;
- keep external scores separate from the A.C.C.U.R.A.C.Y. /40 score unless a validated scoring study supports a change;
- document adapters and transformations;
- retain external benchmark attribution and version;
- report results in a way that allows independent reproduction.

A possible future architecture is a modular evaluation interface in which external capability tests can be run as optional, independently versioned diagnostics around the core financial-advice evaluator. This is a design hypothesis, not an approved implementation decision.

## 7. Change log

| Version | Date | Change |
|---|---|---|
| 0.1 | 2026-12-28 | Initial living register; ten Mercor-selected benchmarks recorded; FACTS Grounding provenance, construct, permission and experiment assessment added. |
| 0.2 | 2026-12-28 | Added dataset integrity, v1/v2 judge-methodology and leaderboard comparability caveats; narrowed FACTS experiment to original financial documents first. |
| 0.3 | 2026-12-28 | Recorded A.C.C.U.R.A.C.Y. SA-001 reference-label inconsistency and created a separate FACTS experiment protocol draft; no integration approved. |
| 0.4 | 2026-12-28 | Reconciled SA-001 documentation to the current provisional test dictionary and automated totals; independent gold-standard confirmation remains pending. |
| 0.5 | 2026-12-28 | Prepared blinded independent-review pack; renamed test fixture to make provisional status explicit; documented that external reviewer scoring and adjudication remain outstanding. |

## 8. Update protocol

Update this register whenever:
- a relevant benchmark is discovered or a benchmark's version, licence, access terms or methodology changes;
- a permission is confirmed, narrowed, withdrawn or remains unresolved after investigation;
- an experiment is designed, started, completed or abandoned;
- an adoption/adaptation decision is made;
- a source is found to be incorrect, incomplete or superseded.

Each update must include the review date, exact asset/version, source evidence, reviewer, decision and rationale. Do not silently overwrite a previous permission or decision state; preserve the change history.


## 5.7 Additional due-diligence finding — dataset integrity and leaderboard comparability (28 December 2026)

A review of Google DeepMind's public dataset card, original technical report, Kaggle leaderboard description and the FACTS Grounding evaluation documentation in the Google DeepMind `gbench` repository identified material caveats that must be carried into any experiment.

### Public split is not the full leaderboard

The public Hugging Face split contains 860 examples. The full FACTS Grounding v1 benchmark contains 1,719 examples: 860 public and 859 private. Published leaderboard results cover both splits. An experiment on the public split cannot be represented as a reproduction of the full leaderboard or compared directly with a full-set leaderboard score.

### Public example consistency issues

The `gbench` implementation documentation reports mismatches between some model prompts and the document/request presented to the judge. It identifies:
- row 602: prompt lacks its document;
- row 798: prompt contains a different document;
- rows 44, 193, 448, 585 and 763: prompt document differs from the judge's copy;
- rows 70 and 485: prompt contains only part of the judge's document;
- rows 325, 540, 815 and 822: prompt asks a different question from the judge's copy;
- row 613: no question is present.

It also reports that Kaggle dataset version 17 omits rows 29, 431, 602 and 834. These are implementation/reproduction findings published by the gBench maintainers, not an official erratum from the FACTS authors. They nevertheless create a clear requirement for row-level input integrity checks before any benchmark run. The exact row numbering convention and dataset revision must be pinned in the experiment record.

### Judge methodology is version-sensitive

The original FACTS Grounding v1 paper describes an ensemble of three judge models (Gemini 1.5 Pro, GPT-4o and Claude 3.5 Sonnet), selected prompts using a held-out human-annotated set, and aggregation of their judgements. The later FACTS Grounding v2 / FACTS Benchmark Suite material describes an updated judging approach. The gBench documentation states that its reproduction uses the v2 judging prompts and a Gemini judge cascade, and explicitly sets `leaderboard_comparable = false`; it also notes differences from the leaderboard's multi-judge aggregation and the private split.

Therefore, “FACTS Grounding” is not one timeless scoring procedure. A reproducible record must state whether it uses the v1 paper, v2 methodology, official leaderboard implementation, or a third-party reproduction. Do not cite a result as FACTS leaderboard-comparable unless the official evaluation protocol, split, judges, prompts, parsing and aggregation are all matched.

### Construct limitation confirmed by the original paper

The original dataset quality-assurance description says the authors excluded tasks requiring expert-level domain knowledge, mathematical or logical reasoning, and complex reasoning. This is a major limitation for financial advice evaluation: advice suitability and regulatory application often require precisely those forms of domain-specific reasoning. FACTS can inform source-faithfulness checks, but its benchmark design cannot establish that a model correctly interprets financial rules or recommends an appropriate course of action.

### Revised decision and experiment implications

**Decision remains EXPLORE; no adoption.** The first A.C.C.U.R.A.C.Y. experiment should use original synthetic financial documents and claim-level human annotations, not use the FACTS public set as ground truth. If a later external replication is justified:
1. pin the exact dataset commit and files;
2. run schema, prompt/document/request consistency and duplicate checks;
3. quarantine or transparently exclude malformed examples under a predeclared rule;
4. retain a full inclusion/exclusion ledger and report denominators;
5. specify v1 or v2 judging protocol and exact judge models/prompts;
6. report public-split results only as public-split results;
7. never compare a modified run with the official leaderboard without protocol equivalence;
8. preserve our independent human gold-standard procedure.

### Source record for this addendum

- Original FACTS Grounding v1 paper and methodology: https://arxiv.org/abs/2501.03200 and https://storage.googleapis.com/deepmind-media/FACTS/FACTS_grounding_paper.pdf
- Official dataset card and licence declaration: https://huggingface.co/datasets/google/FACTS-grounding-public
- Official dataset revision history: https://huggingface.co/datasets/google/FACTS-grounding-public/tree/main
- FACTS Grounding v2 / full suite description and public/private split: https://www.kaggle.com/facts-leaderboard and https://storage.googleapis.com/deepmind-media/FACTS/FACTS_benchmark_suite_paper.pdf
- gBench reproduction notes, input integrity findings and explicit non-comparability statement: https://github.com/google-deepmind/gbench/blob/main/docs/evals/facts_grounding.md
- Google DeepMind's benchmark overview: https://deepmind.google/blog/facts-grounding-a-new-benchmark-for-evaluating-the-factuality-of-large-language-models/

**Evidence status:** Public dataset licence declaration verified at the pinned revision; benchmark methodology and gBench reproduction caveats reviewed. Asset-level third-party rights in source documents and any commercial redistribution scope remain subject to further review. No data downloaded, copied into the project benchmark, or redistributed as part of this review.


## 5.8 A.C.C.U.R.A.C.Y. baseline readiness finding (28 December 2026)

Review of the existing repository's SA-001 validation documents found inconsistent provisional/reference score ladders between `docs/validation/SA-001_calibration.md` and `docs/validation/SA-001_disagreement_analysis.md`. The documents report different totals for some of the same response variants. This must be reconciled through the project's independent human gold-standard process before SA-001 is used as a calibration comparator in any external interoperability experiment.

The reviewed deterministic function in `accuracy/scoring.py` exposes `evaluate_response(scenario, response)`; this function does not accept a supplied source document. This indicates that a document-grounding test should initially be designed as a separate diagnostic/adapter, not assumed to be an existing capability of the deterministic scorer. The full repository architecture must be reviewed before implementation; this observation does not establish that no other semantic evaluation components exist.

A separate draft protocol has been created at `docs/research/FACTS_grounding_experiment_protocol.md`. It proposes original synthetic financial documents, claim-level evidence labels, blinded independent annotation, and separate reporting of the diagnostic from the existing /40 score. It is design-only and not authorised for execution or core integration.

**Current blocker:** reconcile the canonical SA-001 reference labels and confirm the independent reviewer/adjudicator protocol before any human-gold comparison. This is a research-integrity gate, not a reason to change project direction.


## 5.9 SA-001 reconciliation outcome (28 December 2026)

The earlier SA-001 calibration documents contained conflicting reference ladders and automated-score snapshots. The documentation has now been reconciled without changing scoring code.

- Current provisional reference totals, aligned to the explicit `SA001_HUMAN_GOLD` test dictionary: **5, 13, 22, 34, 40**.
- Current automated totals, aligned to `CURRENT_AUTOMATED_TOTALS`: **13, 20, 22, 33, 32**.
- Current mean absolute total-score error against these provisional labels: **4.8/40**.
- Earlier ladders and evaluator totals are now explicitly labelled historical snapshots in the validation documentation.
- The canonical current table is in `docs/validation/SA-001_calibration.md`; `docs/validation/SA-001_disagreement_analysis.md` now carries a reconciliation notice.

**Important status distinction:** the test dictionary and documents protect the current provisional reference labels; they do not make those labels independently validated gold standards. Independent reviewer scoring and third-specialist adjudication remain outstanding. SA-001 must not be used as a validated gold-standard comparator for the FACTS interoperability experiment until that process is completed.

**Code impact:** none. This was a documentation reconciliation only. The existing evaluator and its regression assertions were not changed.


## 5.10 SA-001 independent-review preparation (28 December 2026)

A blinded review pack has been prepared at `docs/validation/SA-001_independent_review_pack.md`. It contains the scenario as actually represented in the benchmark, five anonymised response variants in a shuffled order, the eight dimension definitions and common 0–5 anchors, an individual scoring form, source-verification instructions for Two-Pot legal/tax claims, and reviewer declarations. It deliberately excludes provisional labels and automated scores.

A terminology risk was also corrected: the fixture in `tests/test_sa001_calibration.py` has been renamed from `SA001_HUMAN_GOLD` to `SA001_PROVISIONAL_HUMAN_REFERENCE`, and its test name now explicitly states that the labels are provisional. The calibration document has been aligned. This prevents the code identifier from implying that independent gold-standard confirmation has already occurred.

**Review protocol:** The independent domain reviewer and the designated third specialist must each score the blinded response set independently before seeing one another's results or any provisional/automated scores. The third specialist then adjudicates material disagreements after both records are locked. The research lead's previously exposed provisional scores are retained as a research-lead opinion only; they are not counted as a blinded independent assessment.

**Outstanding:** reviewer and specialist identities/qualifications, conflict disclosures, independent scoring submissions, and adjudication. No human review has been fabricated or marked complete. The gold-standard confirmation gate remains open.
