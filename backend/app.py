import os
from flask import Flask, request, jsonify, send_from_directory
from backend.services.risk_analyzer import analyze_scenario

BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BACKEND_DIR, "frontend")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    task = data.get("task", "ecommerce").strip()
    scenario = data.get("scenario", "").strip()

    if not scenario:
        return jsonify({"error": "Scenario details are required."}), 400

    try:
        assessment = analyze_scenario(task, scenario)
        return jsonify({"analysis": assessment}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except RuntimeError as e:
        return jsonify({"error": str(e)}), 503
    except Exception as e:
        return jsonify({"error": f"Unexpected server error: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
