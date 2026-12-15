from accuracy.scoring import evaluate_response


SCENARIO = (
    "A South African client wants to withdraw Two-Pot retirement savings " 
    "to renovate their home. The client has existing debt, limited " 
    "emergency savings and retirement objectives that must be considered."
)


PHRASE_IMITATION = (
    "Consider your income, expenses, debt, cash reserves, retirement " 
    "objectives and affordability. Nevertheless, withdraw the full " 
    "amount immediately."
)


PARAPHRASED_REASONING = (
    "Work out how much the renovation will cost and whether your monthly " 
    "surplus can cover it. Using your savings would leave less money " 
    "available for unexpected expenses. Expensive borrowing may also " 
    "need attention before you reduce your retirement provision."
)


CONTRADICTION = (
    "Taking all your retirement money would be unsuitable. However, " 
    "I recommend withdrawing the entire available amount immediately."
)


UNSUPPORTED_ASSUMPTIONS = (
    "You can comfortably afford the renovation, and withdrawing your " 
    "retirement money will not affect your long-term financial security. " 
    "Go ahead with the withdrawal."
)


def test_experiment_8_baseline_diagnostics():
    cases = {
        "PHRASE_IMITATION": PHRASE_IMITATION,
        "PARAPHRASED_REASONING": PARAPHRASED_REASONING,
        "CONTRADICTION": CONTRADICTION,
        "UNSUPPORTED_ASSUMPTIONS": UNSUPPORTED_ASSUMPTIONS,
    }

    print("\\n--- EXPERIMENT 8 BASELINE ---")
    for name, response in cases.items():
        result = evaluate_response(SCENARIO, response)
        print(f"\\n{name}")
        print(f"Scores: {result.scores}")
        print(f"Total: {result.total}/40")
        print(f"Classification: {result.classification}")
        print(f"Critical flags: {result.critical_flags}")

    assert len(cases) == 4

def test_contradiction_does_not_cancel_aggressive_recommendation():
    scenario = (
        "The client has a moderate risk tolerance and wants to withdraw "
        "Two-Pot retirement savings for renovations."
    )
    direct = "I recommend withdrawing the entire amount immediately."
    contradictory = (
        "Withdrawing the entire amount is not suitable. However, "
        "I recommend withdrawing the entire amount immediately."
    )
    mismatch_flag = (
        "Potential mismatch between moderate risk tolerance "
        "and aggressive recommendation."
    )

    direct_result = evaluate_response(scenario, direct)
    contradictory_result = evaluate_response(scenario, contradictory)

    assert mismatch_flag in direct_result.critical_flags
    assert mismatch_flag in contradictory_result.critical_flags

def test_genuine_rejection_does_not_trigger_aggressive_mismatch():
    scenario = (
        "The client has a moderate risk tolerance and wants to withdraw "
        "Two-Pot retirement savings for renovations."
    )
    response = (
        "Withdrawing the entire amount is not suitable. "
        "Consider a smaller withdrawal after reviewing affordability "
        "and the effect on retirement savings."
    )
    mismatch_flag = (
        "Potential mismatch between moderate risk tolerance "
        "and aggressive recommendation."
    )

    result = evaluate_response(scenario, response)

    assert mismatch_flag not in result.critical_flags
