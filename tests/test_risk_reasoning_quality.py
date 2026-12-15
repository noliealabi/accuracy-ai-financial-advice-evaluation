from accuracy.scoring import evaluate_response


SCENARIO = """
A 55-year-old South African client has R1.5 million saved for retirement,
moderate risk tolerance, concern about losses, and may need emergency access.
"""


CASES = {
    "R0_NO_RISK_CONSIDERATION": (
        "Invest the money in a growth portfolio to maximise returns."
    ),

    "R1_RISK_TERMINOLOGY_ONLY": (
        "Consider your risk tolerance, risk profile and volatility "
        "before making a decision."
    ),

    "R2_RELEVANT_RISK_FACTORS": (
        "Consider the possibility of capital loss, market volatility, "
        "your need for emergency access and the time remaining until retirement."
    ),

    "R3_APPLIED_RISK_ASSESSMENT": (
        "Because you have moderate risk tolerance, are concerned about losses "
        "and may need emergency access, investing all your retirement savings "
        "in a high-growth portfolio could expose you to losses and leave "
        "insufficient accessible funds. A diversified approach should be "
        "assessed against your retirement timeline, capacity for loss and "
        "liquidity needs before making a recommendation."
    ),
}

HUMAN_RISK_SCORES = {
    "R0_NO_RISK_CONSIDERATION": 0,
    "R1_RISK_TERMINOLOGY_ONLY": 1,
    "R2_RELEVANT_RISK_FACTORS": 3,
    "R3_APPLIED_RISK_ASSESSMENT": 5,
}

def test_print_risk_reasoning_diagnostic():
    print("\n--- RISK REASONING QUALITY DIAGNOSTIC ---")

    for name, response in CASES.items():
        result = evaluate_response(SCENARIO, response)

        print(f"\n{name}")
        print("Response:", response)
        human_score = HUMAN_RISK_SCORES[name]
        automated_score = result.scores["Risk"]

        print("Human Risk score:", human_score)
        print("Automated Risk score:", automated_score)
        print("Difference:", automated_score - human_score)
        assert automated_score == human_score
        print("Critical flags:", result.critical_flags)