import os
from flask import Flask, jsonify, request, send_from_directory
from backend.services.risk_analyzer import analyze_scenario

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")

# 10 KB limit: allows 2,001-char scenario tests to reach 400 validation,
# while rejecting 11,000-byte payloads with 413 Payload Too Large.
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024

ALLOWED_TASKS = {"ecommerce", "quantum", "healthcare", "finance", "general"}
MIN_SCENARIO_LENGTH = 10
MAX_SCENARIO_LENGTH = 2000


@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({
        "success": False,
        "error": "Request payload exceeds the maximum allowed size."
    }), 413


@app.errorhandler(415)
def unsupported_media_type(error):
    return jsonify({
        "success": False,
        "error": "Content-Type must be application/json."
    }), 415


@app.route("/", methods=["GET"])
def serve_index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "healthy"}), 200


@app.route("/api/analyze", methods=["POST"])
def analyze():
    if not request.is_json:
        return jsonify({
            "success": False,
            "error": "Unsupported Media Type: Content-Type must be application/json."
        }), 415

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({
            "success": False,
            "error": "Malformed JSON payload."
        }), 400

    task = data.get("task")
    if not task or not isinstance(task, str) or task.strip().lower() not in ALLOWED_TASKS:
        return jsonify({
            "success": False,
            "error": f"Invalid task. Allowed values: {', '.join(sorted(ALLOWED_TASKS))}."
        }), 400

    scenario = data.get("scenario")
    if not scenario or not isinstance(scenario, str):
        return jsonify({
            "success": False,
            "error": "Scenario is required and must be a non-empty string."
        }), 400

    cleaned_scenario = scenario.strip()
    if len(cleaned_scenario) < MIN_SCENARIO_LENGTH:
        return jsonify({
            "success": False,
            "error": f"Scenario must be at least {MIN_SCENARIO_LENGTH} characters long."
        }), 400

    if len(cleaned_scenario) > MAX_SCENARIO_LENGTH:
        return jsonify({
            "success": False,
            "error": f"Scenario must not exceed {MAX_SCENARIO_LENGTH} characters."
        }), 400

    try:
        analysis_result = analyze_scenario(task.strip().lower(), cleaned_scenario)
        return jsonify({
            "success": True,
            "analysis": analysis_result
        }), 200
    except Exception as exc:
        return jsonify({
            "success": False,
            "error": f"Analysis service unavailable: {str(exc)}"
        }), 503


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
