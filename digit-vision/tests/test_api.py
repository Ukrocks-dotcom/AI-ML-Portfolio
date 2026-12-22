import unittest
from fastapi.testclient import TestClient
from api import app
from main import dataset


class ApiTests(unittest.TestCase):
    def test_health_home_and_prediction(self):
        with TestClient(app) as client:
            self.assertEqual(client.get("/health").json(), {"status": "ready"})
            self.assertEqual(client.get("/").status_code, 200)
            _, x_test, _, _ = dataset()
            response = client.post("/predict", json={"pixels": x_test[0].tolist()})
            self.assertEqual(response.status_code, 200)
            self.assertIn(response.json()["digit"], range(10))
            self.assertEqual(client.post("/predict", json={"pixels": [0]*63}).status_code, 422)
            self.assertEqual(client.post("/predict", json={"pixels": [99]*64}).status_code, 422)
