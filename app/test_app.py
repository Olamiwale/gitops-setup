
import unittest

from app import app


class TestApplication(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_home_endpoint(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["status"],
            "running"
        )

    def test_health_endpoint(self):
        response = self.client.get("/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json["status"],
            "healthy"
        )

    def test_items_endpoint(self):
        response = self.client.get("/api/items")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json), 3)


if __name__ == "__main__":
    unittest.main()
