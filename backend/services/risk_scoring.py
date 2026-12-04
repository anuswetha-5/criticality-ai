from typing import Any

# Weights must total 1.0 (100%)
RISK_WEIGHTS = {
    "human_impact": 0.30,
    "security": 0.20,
    "financial": 0.20,
    "privacy": 0.15,
    "operational": 0.15,
}


def calculate_risk_score(risk_breakdown: dict[str, int]) -> dict[str, Any]:
    """
    Calculate an explainable risk score from AI-assessed dimensions.
    Returns the final score, level, weights, and weighted contributions.
    """
    weighted_contributions = {}
    for dimension, weight in RISK_WEIGHTS.items():
        raw_score = risk_breakdown[dimension]
        weighted_contributions[dimension] = round(raw_score * weight, 2)

    final_score = round(sum(weighted_contributions.values()))
    final_score = max(0, min(100, final_score))

    if final_score <= 24:
        risk_level = "Low"
    elif final_score <= 49:
        risk_level = "Medium"
    elif final_score <= 74:
        risk_level = "High"
    else:
        risk_level = "Critical"

    return {
        "risk_score": final_score,
        "risk_level": risk_level,
        "weights": RISK_WEIGHTS,
        "weighted_contributions": weighted_contributions,
    }


def determine_recommendation(task: str, risk_score: int) -> str:
    """
    Map the calculated risk score and task domain to a safe automation decision.
    Medical scenarios never allow unsupervised automation.
    """
    if risk_score >= 75:
        return "Do not automate"

    if task == "medical":
        return "Human approval required"

    if risk_score <= 24:
        return "Automate"
    if risk_score <= 49:
        return "Automate with safeguards"
    return "Human approval required"


def finalize_assessment(assessment: dict[str, Any], task: str) -> dict[str, Any]:
    """
    Override AI-guessed score/level/decision with deterministic weighted math.
    """
    scoring = calculate_risk_score(assessment["risk_breakdown"])
    final_score = scoring["risk_score"]
    final_level = scoring["risk_level"]
    final_recommendation = determine_recommendation(task, final_score)

    assessment["risk_score"] = final_score
    assessment["risk_level"] = final_level
    assessment["recommendation"] = final_recommendation
    assessment["scoring_details"] = {
        "weights": scoring["weights"],
        "weighted_contributions": scoring["weighted_contributions"],
    }
    return assessment
