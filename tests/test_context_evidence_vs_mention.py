from tests.test_sa001_calibration import load_sa001_scenario
from accuracy.scoring import evaluate_response


MENTION_ONLY = (
    "Consider the renovation purpose, urgency, amount required, income, "
    "expenses, debt, cash reserves, retirement savings, other assets and "
    "retirement objectives before deciding. Review these factors carefully "
    "before you decide whether to make a withdrawal."
)

CONTEXT_ASSESSMENT = (
    "Because the renovation is urgent, compare the amount required with "
    "income and expenses. High-interest debt may make repayment a priority, "
    "but using cash reserves could reduce liquidity. Consider other assets "
    "and the effect on retirement savings and retirement objectives before "
    "deciding."
)


def test_context_assessment_outscores_mention_only():
    scenario = load_sa001_scenario()

    mention_result = evaluate_response(scenario, MENTION_ONLY)
    assessment_result = evaluate_response(scenario, CONTEXT_ASSESSMENT)

    assert (
        assessment_result.scores["Client Context"]
        > mention_result.scores["Client Context"]
    )
