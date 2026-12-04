ALLOWED_TASKS = {
    "ecommerce",
    "medical",
    "quantum",
}


def validate_analysis_input(task: str, scenario: str) -> None:
    if task not in ALLOWED_TASKS:
        raise ValueError("Invalid task selection.")

    if not isinstance(scenario, str):
        raise ValueError("Scenario must be text.")

    scenario = scenario.strip()
    if not scenario:
        raise ValueError("Scenario cannot be empty.")

    if len(scenario) < 10:
        raise ValueError("Please provide a more detailed scenario.")

    if len(scenario) > 2000:
        raise ValueError("Scenario must be under 2000 characters.")
