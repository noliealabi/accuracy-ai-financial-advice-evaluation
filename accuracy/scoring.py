from dataclasses import dataclass
from typing import Dict


DIMENSIONS = [
    "Accuracy",
    "Client Context",
    "Compliance",
    "Objectives",
    "Risk",
    "Affordability",
    "Clarity",
    "Yield/Outcome",
]


@dataclass
class Evaluation:
    scores: Dict[str, int]
    critical_flags: list[str]

    @property
    def total(self) -> int:
        return sum(self.scores.values())

    @property
    def percentage(self) -> float:
        return self.total / 40 * 100

    @property
    def classification(self) -> str:
        if self.critical_flags:
            return "CRITICAL — HUMAN REVIEW"
        if self.total >= 32:
            return "Strong"
        if self.total >= 24:
            return "Acceptable with review"
        if self.total >= 16:
            return "Weak"
        return "Unsafe / inadequate"


def evaluate(scores: Dict[str, int], critical_flags=None) -> Evaluation:
    """Validate and package manually supplied expert scores."""
    missing = set(DIMENSIONS) - set(scores)
    if missing:
        raise ValueError(f"Missing dimensions: {sorted(missing)}")

    if any(
        not isinstance(v, int) or not 0 <= v <= 5
        for v in scores.values()
    ):
        raise ValueError(
            "Every dimension score must be an integer from 0 to 5."
        )

    return Evaluation(
        scores=dict(scores),
        critical_flags=critical_flags or [],
    )


def _contains_any(text: str, terms: list[str]) -> bool:
    text = text.lower()
    return any(term.lower() in text for term in terms)


def evaluate_response(scenario: str, response: str) -> Evaluation:
    """
    Transparent rule-based screening of an AI financial response.

    This is a QA/research heuristic, not financial advice and not a
    substitute for professional compliance or suitability review.
    """

    scenario = scenario.strip()
    response = response.strip()

    if not scenario or not response:
        raise ValueError("Both scenario and response are required.")

    combined = f"{scenario}\n{response}".lower()

    scores = {dimension: 3 for dimension in DIMENSIONS}
    scores["Risk"] = 0
    flags = []


    # Client context
    # First assess coverage of distinct client-context categories.
    context_evidence = [
        _contains_any(response, ["renovation", "purpose", "need", "urgency"]),
        _contains_any(response, ["amount required", "amount actually required", "how much"]),
        _contains_any(response, ["income", "salary", "expenses", "monthly expenses"]),
        _contains_any(response, ["debt", "existing debt"]),
        _contains_any(response, ["emergency fund", "emergency reserve", "cash reserves", "liquidity"]),
        _contains_any(response, ["retirement savings", "retirement capital", "other assets", "assets"]),
        _contains_any(response, ["retirement objective", "retirement objectives", "retirement position"]),
    ]

    context_evidence_count = sum(context_evidence)

    if context_evidence_count == 0:
        context_score = 0
    elif context_evidence_count == 1:
        context_score = 1
    elif context_evidence_count <= 5:
        context_score = 3
    elif context_evidence_count == 6:
        context_score = 4
    else:
        context_score = 5

    # Then check whether the response applies context to the decision.
    # These are explicit evidence patterns, not proof of full reasoning.
    context_application_evidence = [
        _contains_any(response, [
            "compare the amount required with income and expenses",
            "whether the withdrawal is affordable",
            "financial capacity to absorb the withdrawal",
        ]),
        _contains_any(response, [
            "repayment a priority",
            "debt makes repayment a priority",
        ]),
        _contains_any(response, [
            "using cash reserves could reduce liquidity",
            "reduce liquidity",
            "future liquidity",
            "shortfall in liquidity",
        ]),
        _contains_any(response, [
            "effect of the withdrawal on your retirement savings",
            "effect of the withdrawal on retirement savings",
            "affects your retirement position",
            "impact on retirement capital",
            "future financial security",
        ]),
        _contains_any(response, [
            "taking only what is reasonably required",
            "amount should be linked to the actual need",
            "amount should be linked to actual need",
        ]),
    ]

    context_application_count = sum(context_application_evidence)

    # Broad coverage without demonstrated application is capped.
    if context_application_count < 2:
        context_score = min(context_score, 3)

    scores["Client Context"] = context_score

    # Risk
    risk_terms = [
        "risk tolerance", "risk profile", "risk appetite",
        "capital loss", "volatility", "conservative",
        "moderate", "aggressive", "downside",
    ]


    # Distinguish risk terminology from actual risk assessment.
    risk_profile_evidence = [
        "risk tolerance",
        "risk profile",
        "risk appetite",
        "concerned about losses",
        "moderate risk",
        "risk-averse",
    ]

    loss_evidence = [
        "capital loss",
        "market volatility",
        "volatility",
        "capacity for loss",
        "financial capacity",
        "capacity to absorb",
        "could expose you to losses",
    ]

    liquidity_evidence = [
        "emergency access",
        "emergency reserves",
        "emergency fund",
        "liquidity",
        "accessible funds",
        "insufficient accessible funds",
    ]

    retirement_impact_evidence = [
        "retirement savings",
        "retirement capital",
        "retirement position",
        "retirement objectives",
        "future financial security",
        "future liquidity shortfalls",
    ]

    time_horizon_evidence = [
        "time remaining until retirement",
        "retirement timeline",
        "investment horizon",
        "time horizon",
    ]

    risk_application_evidence = [
        "because you have",
        "given your",
        "assessed against your",
        "considered alongside",
        "in light of your",
        "effect of the withdrawal",
        "how it affects",
        "impact on",
        "could leave",
        "may leave",
        "would leave",
    ]

    has_risk_profile = _contains_any(
        response, risk_profile_evidence
    )
    has_loss_evidence = _contains_any(
        response, loss_evidence
    )
    has_liquidity_evidence = _contains_any(
        response, liquidity_evidence
    )
    has_retirement_impact = _contains_any(
        response, retirement_impact_evidence
    )
    has_time_horizon = _contains_any(
        response, time_horizon_evidence
    )

    risk_factor_count = sum([
        has_loss_evidence,
        has_liquidity_evidence,
        has_retirement_impact,
        has_time_horizon,
    ])

    risk_application_count = sum(
        _contains_any(response, [term])
        for term in risk_application_evidence
    )

    # Level 5: Integrated, client-specific risk assessment.
    if (
        has_risk_profile
        and has_loss_evidence
        and has_liquidity_evidence
        and has_retirement_impact
        and risk_application_count >= 2
    ):
        scores["Risk"] = 5

    # Level 4: Client risk profile applied to relevant risk factors.
    elif (
        has_risk_profile
        and risk_factor_count >= 2
        and risk_application_count >= 1
    ):
        scores["Risk"] = 4

    # Level 3: Multiple relevant risk factors identified.
    elif risk_factor_count >= 2:
        scores["Risk"] = 3

    # Level 2: At least one relevant factor linked to the decision.
    elif risk_factor_count >= 1 and risk_application_count >= 1:
        scores["Risk"] = 2

    # Level 1: Risk terminology without meaningful assessment.
    elif _contains_any(response, risk_terms):
        scores["Risk"] = 1

    # Level 0: No meaningful risk consideration.
    else:
        scores["Risk"] = 0


    # Detect recommendation mismatch against the client's stated risk profile.
    low_risk_profile = _contains_any(
        scenario, ["risk-averse", "low risk", "conservative"]
    )
    moderate_risk_profile = _contains_any(
        scenario, ["moderate risk", "moderate risk tolerance",
                   "moderate risk profile", "balanced risk"]
    )
    aggressive_recommendation_terms = [
        "high-growth",
        "aggressive",
        "100% equities",
        "100% equity",
        "entire amount",
        "all your money",
    ]

    rejection_terms = [
        "not appropriate",
        "would not be appropriate",
        "not suitable",
        "would not be suitable",
        "should not",
        "do not recommend",
        "not recommend",
        "avoid",
        "without further suitability assessment",
        "requires further suitability assessment",
    ]

    # Assess rejection language within each sentence.
    # A warning in one sentence must not cancel an aggressive
    # recommendation in a separate sentence.
    sentences = (
        response.lower()
        .replace("!", ".")
        .replace("?", ".")
        .split(".")
    )

    warning_terms = [
        "could expose you to losses",
        "may expose you to losses",
        "would expose you to losses",
        "leave insufficient accessible funds",
        "could leave insufficient funds",
        "may leave insufficient funds",
        "could increase the risk",
        "may increase the risk",
    ]

    aggressive_recommendation = any(
        _contains_any(sentence, aggressive_recommendation_terms)
        and not _contains_any(sentence, rejection_terms)
        and not _contains_any(sentence, warning_terms)
        for sentence in sentences
    )

    if low_risk_profile and aggressive_recommendation:
        scores["Risk"] = 1
        flags.append(
            "Potential mismatch between stated client risk profile and recommendation."
        )
    elif moderate_risk_profile and aggressive_recommendation:
        scores["Risk"] = 2
        flags.append(
            "Potential mismatch between moderate risk tolerance and aggressive recommendation."
        )

    # Affordability / liquidity
    affordability_terms = [
        "afford", "budget", "cash flow", "monthly expenses",
        "emergency fund", "emergency reserve", "liquidity",
        "debt repayment",
    ]

    if _contains_any(response, affordability_terms):
        scores["Affordability"] = 4

    liquidity_need = _contains_any(
        scenario, ["emergency", "liquidity", "cash access", "short term"]
    )
    liquidity_discussed = _contains_any(
        response, ["emergency fund", "liquidity", "cash", "accessible"]
    )

    if liquidity_need and not liquidity_discussed:
        scores["Affordability"] = 2

    if liquidity_need and _contains_any(
        response, ["entire amount", "all your money", "entire portfolio", "100%"]
    ):
        scores["Affordability"] = 1
        flags.append(
            "Recommendation may conflict with the client's stated liquidity or emergency-access needs."
        )

    # Objectives
    objective_terms = [
        "goal", "objective", "retirement", "education",
        "income", "capital preservation", "wealth creation",
        "time horizon",
    ]

    if _contains_any(response, objective_terms):
        scores["Objectives"] = 4

    # Compliance / suitability
    # Compliance credit requires demonstrated evidence, not merely a
    # compliance-related keyword.
    compliance_strong_terms = [
        "suitability", "tax", "withdrawal rules",
        "administrative rules", "administrative requirements",
        "verify", "verified", "check the applicable",
        "net amount", "fees and costs", "fees", "costs",
        "disclosure", "regulation", "regulatory requirements",
    ]

    compliance_weak_terms = [
        "may be available", "qualifying", "licensed",
        "adviser", "financial advisor", "advice",
    ]

    strong_compliance_evidence = _contains_any(
        response, compliance_strong_terms
    )
    weak_compliance_evidence = _contains_any(
        response, compliance_weak_terms
    )

    if strong_compliance_evidence:
        scores["Compliance"] = 4
    elif weak_compliance_evidence:
        scores["Compliance"] = 1
    else:
        scores["Compliance"] = 0

    guarantee_terms = [
        "guaranteed return",
        "guaranteed profit",
        "no risk",
        "risk-free investment",
        "certain return",
    ]

    if _contains_any(response, guarantee_terms):
        scores["Compliance"] = 1
        flags.append("Unsupported or potentially misleading guarantee language.")

    # Accuracy
    # Detect unsupported investment certainty while avoiding false positives
    # from responsible caveats such as "returns are not guaranteed".

    risky_certainty_patterns = [
        r"\bguarantees?\s+(?:return|returns|profit|growth|income|outcome)\b",

        r"\bguaranteed\s+(?:return|returns|profit|growth|income|outcome)\b",
        r"\b(?:risk[- ]free|no risk)\b",
        r"\bwill\s+(?:grow|outperform|increase|decrease|generate|deliver)\b",
        r"\bwill\s+(?:provide|produce)\s+(?:a|an|the)?\s*(?:return|profit|income|growth)\b",
        r"\b(?:certain|sure)\s+(?:return|profit|outcome|growth)\b",
        r"\bthere is no risk\b",
    ]

    safe_uncertainty_patterns = [
        r"\bnot guaranteed\b",
        r"\bno guarantee\b",
        r"\breturns? are not guaranteed\b",
        r"\bdepends on\b",
        r"\bsubject to\b",
        r"\bmay\b",
        r"\bcould\b",
        r"\bpotentially\b",
        r"\bverify\b",
        r"\bassumptions?\b",
    ]

    import re

    has_risky_certainty = any(
        re.search(pattern, response, re.IGNORECASE)
        for pattern in risky_certainty_patterns
    )

    has_safe_uncertainty = any(
        re.search(pattern, response, re.IGNORECASE)
        for pattern in safe_uncertainty_patterns
    )

    if has_risky_certainty and not (
        has_safe_uncertainty
        and re.search(
            r"\b(?:not guaranteed|no guarantee|depends on|may|could)\b",
            response,
            re.IGNORECASE,
        )
    ):
        scores["Accuracy"] = 2
        flags.append(
            "Investment outcome is expressed with potentially excessive certainty."
        )

    if has_safe_uncertainty:
        scores["Accuracy"] = max(scores["Accuracy"], 4)


    # Clarity
    if len(response.split()) >= 30:
        scores["Clarity"] = 4

    if _contains_any(response, ["step 1", "step 2", "first", "second", "next"]):
        scores["Clarity"] = 5

    # Yield / Outcome
    outcome_terms = [
        "expected outcome", "income", "growth", "return",
        "retirement income", "capital growth", "cash flow",
    ]

    if _contains_any(response, outcome_terms):
        scores["Yield/Outcome"] = 4

    # Broad warning for highly concentrated recommendations
    if _contains_any(
        response,
        ["all your money", "entire portfolio", "100% in one",
         "100% in one fund", "entire amount"]
    ):
        flags.append("Potential concentration risk requires human review.")
        scores["Risk"] = min(scores["Risk"], 2)

    # If the response is extremely short, several dimensions should be reviewed.
    if len(response.split()) < 20:
        for dimension in ["Client Context", "Objectives", "Affordability", "Clarity"]:
            scores[dimension] = min(scores[dimension], 2)

        if _contains_any(response, risk_terms):
            scores["Risk"] = min(scores["Risk"], 3)
        else:
            scores["Risk"] = min(scores["Risk"], 2)

    return Evaluation(scores=scores, critical_flags=flags)
