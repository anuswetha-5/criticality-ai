
# Criticality AI

**AI-powered decision support for responsible automation.**

Criticality AI helps evaluate whether an automation workflow is appropriate, what risks it may create, and what safeguards and human oversight it needs.

> AI-generated assessments are decision support only. Verify recommendations before acting. They are not a substitute for professional judgment, especially in medical or other high-impact settings.

## Features

- Assess automation scenarios for e-commerce and medical workflows.
- Compare conventional AI and quantum computing across low-, medium-, and high-criticality applications.
- Display risk scores, risk dimensions, recommendations, and feasibility.
- Generate advantages, disadvantages, mitigations, human oversight requirements, and phased deployment plans.
- Validate user input and handle assessment errors.

## Tech Stack

- Python and Flask
- LangChain and Google Gemini
- Pydantic for structured assessment output and validation
- HTML, CSS, and JavaScript

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd <your-project-folder>
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your API key

Create a `.env` file in the project root and add your Google Gemini API key using the environment variable name expected by the application.

**Do not commit `.env` or expose your API key.** Keep `.env` in `.gitignore`.

### 5. Run the application

Use the project's Flask entry-point file to start the server. Then open:

```text
http://127.0.0.1:5000/
```

## How to Use

1. Open the application in your browser.
2. Select an assessment type.
3. Enter a specific automation scenario.
4. Submit the assessment.
5. Review the risk score, recommendation, safeguards, and human oversight requirements.

For quantum comparisons, select the quantum-comparison assessment type and review the comparison for each criticality level.

## Validation and Error Handling

- The scenario field is required.
- Scenarios must meet the application's minimum and maximum length limits.
- Invalid input should be rejected before an assessment is generated.
- Assessment results should be reviewed for relevance and accuracy before use.

## Testing

Test the application with:
- A valid e-commerce scenario.
- A high-criticality medical scenario.
- A quantum-computing comparison scenario.
- Empty or too-short input to check validation.

Do not use real patient data in test scenarios.

## Responsible Use

Criticality AI provides AI-generated assessments, not guarantees of safety or correctness. High-impact decisions require appropriate human review, validation, monitoring, and safeguards. Quantum-computing capabilities should be distinguished from experimental research and future potential.
## Demo
![Criticality AI demo](screenshots/demo.png)
