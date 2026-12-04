
from backend.services.risk_analyzer import analyze_scenario

scenarios = {
    "ecommerce": (
        "Automate refund approvals for online purchases "
        "up to a limited dollar amount."
    ),
    "medical": (
        "Use AI to assist doctors in reviewing medical images "
        "and flagging possible abnormalities."
    ),
    "quantum": (
        "Compare AI and quantum computing for automating "
        "routine office tasks, financial decisions, and medical decisions."
    ),
}

for task, scenario in scenarios.items():
    print("\n" + "=" * 60)
    print(f"TESTING TASK: {task.upper()}")
    print("=" * 60)

    try:
        response = analyze_scenario(task, scenario)
        print(response)
    except ValueError as exc:
        print("Validation error:", exc)
    except RuntimeError as exc:
        print("Analysis error:", exc)
