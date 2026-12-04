import json
import unittest
from unittest.mock import patch

from backend.app import app


class TestCriticalityAPI(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_health_check(self):
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    @patch("backend.app.analyze_scenario")
    def test_valid_analysis(self, mock_analyze):
        mock_analyze.return_value = "Sample risk assessment"

        response = self.client.post(
            "/api/analyze",
            json={
                "task": "ecommerce",
                "scenario": "Automate refund approvals under 50 dollars"
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json["success"])
        self.assertEqual(
            response.json["analysis"],
            "Sample risk assessment"
        )
        mock_analyze.assert_called_once()

    def test_invalid_task(self):
        response = self.client.post(
            "/api/analyze",
            json={
                "task": "wrong",
                "scenario": "Automate refund approvals under 50 dollars"
            }
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json)

    def test_missing_scenario(self):
        response = self.client.post(
            "/api/analyze",
            json={"task": "ecommerce"}
        )

        self.assertEqual(response.status_code, 400)

    def test_scenario_too_short(self):
        response = self.client.post(
            "/api/analyze",
            json={
                "task": "ecommerce",
                "scenario": "short"
            }
        )

        self.assertEqual(response.status_code, 400)

    def test_scenario_too_long(self):
        response = self.client.post(
            "/api/analyze",
            json={
                "task": "ecommerce",
                "scenario": "x" * 2001
            }
        )

        self.assertEqual(response.status_code, 400)

    def test_non_json_request(self):
        response = self.client.post(
            "/api/analyze",
            data="not json",
            content_type="text/plain"
        )

        self.assertEqual(response.status_code, 415)

    def test_malformed_json(self):
        response = self.client.post(
            "/api/analyze",
            data='{"task":',
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 400)

    @patch("backend.app.analyze_scenario")
    def test_ai_service_failure(self, mock_analyze):
        mock_analyze.side_effect = RuntimeError("Internal test failure")

        response = self.client.post(
            "/api/analyze",
            json={
                "task": "ecommerce",
                "scenario": "Automate refund approvals under 50 dollars"
            }
        )

        self.assertEqual(response.status_code, 503)
        self.assertIn("error", response.json)

    def test_request_too_large(self):
        response = self.client.post(
            "/api/analyze",
            data=json.dumps({
                "task": "ecommerce",
                "scenario": "x" * 11000
            }),
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 413)


if __name__ == "__main__":
    unittest.main()