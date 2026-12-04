from langchain_core.prompts import ChatPromptTemplate

COMMON_SYSTEM = """You are Criticality AI, an expert AI automation risk advisor.
Respond ONLY with valid raw JSON. Do not include markdown code fences, commentary, or extra text.
Your assessments must be objective, balanced, safety-conscious, and realistic."""

JSON_SCHEMA_INSTRUCTIONS = """Return a JSON object using exactly these keys:
{{
  "task_name": "short scenario title",
  "feasibility": "High, Medium, or Low",
  "risk_score": 0,
  "risk_level": "Low, Medium, High, or Critical",
  "recommendation": "Automate, Automate with safeguards, Human approval required, or Do not automate",
  "summary": "short explanation",
  "risk_breakdown": {{
    "financial": 0,
    "security": 0,
    "operational": 0,
    "privacy": 0,
    "human_impact": 0
  }},
  "advantages": ["exactly 5 strings"],
  "disadvantages": ["exactly 5 strings"],
  "mitigations": ["at least 4 actionable strings"],
  "human_oversight": ["at least 2 strings"],
  "deployment_plan": ["exactly 3 strings"]
}}

Scoring rules:
- risk_score must be an integer between 0 and 100.
- Every risk_breakdown value must be an integer from 0 to 100.
- risk_level: 0-24 Low, 25-49 Medium, 50-74 High, 75-100 Critical."""

ECOMMERCE_PROMPT = ChatPromptTemplate.from_messages([
    ("system", COMMON_SYSTEM),
    ("human", f"""Evaluate this medium-criticality e-commerce automation scenario:

{{scenario}}

{JSON_SCHEMA_INSTRUCTIONS}
- Consider financial limits, fraud prevention, customer experience, privacy, and failure recovery.""")
])

MEDICAL_PROMPT = ChatPromptTemplate.from_messages([
    ("system", COMMON_SYSTEM),
    ("human", f"""Evaluate this high-criticality medical automation scenario:

{{scenario}}

{JSON_SCHEMA_INSTRUCTIONS}

Mandatory clinical safety rules:
- Any scenario involving clinical diagnosis, medical imaging triage, patient care, or medication MUST be assessed as High or Critical risk (risk_score >= 65, human_impact >= 85, privacy >= 80).
- recommendation MUST be "Human approval required" or "Do not automate" (never "Automate" or "Automate with safeguards" for clinical decisions).
- mitigations MUST contain at least 4 concrete clinical, technical, and privacy safeguards (e.g., mandatory clinician sign-off, HIPAA/GDPR privacy protection, bias auditing, and audit logging).
- human_oversight MUST explicitly mandate licensed clinician review and prohibit unsupervised diagnosis, scan dismissal, or medication decisions.
- Do not include e-commerce terms like refunds or claims.""")
])

QUANTUM_PROMPT = ChatPromptTemplate.from_messages([
    ("system", COMMON_SYSTEM),
    ("human", """Compare conventional AI automation with quantum computing for this scenario:

{scenario}

Return a JSON object using exactly these keys:
{{
  "task_name": "short scenario title",
  "feasibility": "High, Medium, or Low",
  "risk_score": 0,
  "risk_level": "Low, Medium, High, or Critical",
  "recommendation": "Automate, Automate with safeguards, Human approval required, or Do not automate",
  "summary": "short explanation",
  "risk_breakdown": {{
    "financial": 0,
    "security": 0,
    "operational": 0,
    "privacy": 0,
    "human_impact": 0
  }},
  "advantages": ["exactly 5 strings"],
  "disadvantages": ["exactly 5 strings"],
  "mitigations": ["at least 4 actionable strings"],
  "human_oversight": ["at least 2 strings"],
  "deployment_plan": ["exactly 3 strings"],
  "quantum_comparison": [
    {{
      "criticality": "Low, Medium, or High",
      "conventional_ai": "current AI capability",
      "quantum_computing": "current quantum capability",
      "maturity": "current technology maturity",
      "recommendation": "practical conclusion",
      "comparison_points": [
        "1. Speed & Throughput: ...",
        "2. Accuracy & Error Rate: ...",
        "3. Hardware & Infrastructure Maturity: ...",
        "4. Cost & Operational Integration: ...",
        "5. Security & Practical Readiness: ..."
      ]
    }}
  ]
}}

Include exactly 3 quantum_comparison entries: Low, Medium, and High criticality.
Each quantum_comparison entry MUST include "comparison_points" with exactly 5 numbered comparison strings ("1. ...", "2. ...", "3. ...", "4. ...", "5. ...") comparing conventional AI vs. quantum computing for that criticality tier.

Scoring rules:
- risk_score must be an integer between 0 and 100.
- Every risk_breakdown value must be an integer from 0 to 100.
- risk_level: 0-24 Low, 25-49 Medium, 50-74 High, 75-100 Critical.
- Quantum computing is emerging/experimental technology. Clearly state that capabilities like quantum cryptographic analysis or large-scale optimization are experimental research areas—NOT production capabilities—and do not replace conventional AI today.""")
])

TASK_PROMPTS = {
    "ecommerce": ECOMMERCE_PROMPT,
    "medical": MEDICAL_PROMPT,
    "quantum": QUANTUM_PROMPT,
}

