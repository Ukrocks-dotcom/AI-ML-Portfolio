import unittest
from fastapi.testclient import TestClient
from api import app


class ApiTests(unittest.TestCase):
    def test_search_and_validation(self):
        with TestClient(app) as client:
            self.assertEqual(client.get("/health").status_code, 200)
            self.assertEqual(client.get("/").status_code, 200)
            data = client.post("/search", json={"query": "precision recall"}).json()
            self.assertEqual(data["status"], "evidence_found")
            self.assertEqual(data["sources"][0]["id"], "classification")
            data = client.post("/search", json={"query": "quasar nebula"}).json()
            self.assertEqual(data["status"], "insufficient_evidence")
            self.assertEqual(client.post("/search", json={"query": "", "k": 3}).status_code, 422)
