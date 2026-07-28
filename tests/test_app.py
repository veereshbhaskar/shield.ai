import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "klproject"))

from app import app


class ShieldAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Shield AI", response.data)

    def test_analysis_endpoint_returns_result(self):
        response = self.client.post(
            "/api/analyze",
            json={"url": "https://example.com"},
        )
        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertIn("trustScore", payload)
        self.assertIn("verdict", payload)


if __name__ == "__main__":
    unittest.main()
