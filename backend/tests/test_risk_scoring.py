from backend.services.risk_scoring import (
    calculate_risk_score,
    determine_recommendation,
)


def test_weighted_score_calculation():
    breakdown = {
        "financial": 40,
        "security": 30,
        "operational": 20,
        "privacy": 15,
        "human_impact": 25,
    }
    result = calculate_risk_score(breakdown)
    assert result["risk_score"] == 27
    assert result["risk_level"] == "Medium"


def test_low_risk_recommendation():
    assert determine_recommendation("ecommerce", 10) == "Automate"


def test_medium_risk_recommendation():
    assert determine_recommendation("ecommerce", 35) == "Automate with safeguards"


def test_high_risk_recommendation():
    assert determine_recommendation("ecommerce", 60) == "Human approval required"


def test_critical_risk_recommendation():
    assert determine_recommendation("ecommerce", 85) == "Do not automate"


def test_medical_requires_human_approval():
    assert determine_recommendation("medical", 10) == "Human approval required"


def test_medical_critical_risk():
    assert determine_recommendation("medical", 90) == "Do not automate"
