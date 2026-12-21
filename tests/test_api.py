import base64
import io
import tempfile
import unittest
from unittest.mock import patch

from backend.app import create_app
from backend.config import TestingConfig


PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8"
    "/x8AAwMCAO+aP6sAAAAASUVORK5CYII="
)


class ApiSmokeTests(unittest.TestCase):
    def setUp(self):
        upload_dir = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.object(TestingConfig, "UPLOAD_FOLDER", upload_dir))
        self.client = create_app("testing").test_client()

    def test_service_overview(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["endpoints"]["detect"], "/api/detect")

    def test_health(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["status"], "healthy")

    def test_multipart_demo_response(self):
        response = self.client.post(
            "/api/detect",
            data={"file": (io.BytesIO(PNG), "demo.png")},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json["filename"], "demo.png")
        self.assertTrue(response.json["analysis_id"])
        self.assertIn("classification", response.json)
        self.assertIn("confidence", response.json)

    def test_missing_file(self):
        response = self.client.post("/api/detect", data={})
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json)

    def test_unsupported_extension(self):
        response = self.client.post(
            "/api/detect",
            data={"file": (io.BytesIO(b"plain text"), "notes.txt")},
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", response.json)


if __name__ == "__main__":
    unittest.main()
