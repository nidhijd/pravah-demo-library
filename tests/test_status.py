import unittest

from pravah_demo import PRODUCT_NAME, health_body, status_payload, verify_summary


class StatusTest(unittest.TestCase):
    def test_health_body(self):
        self.assertEqual(health_body(), b"ok")

    def test_status_payload(self):
        payload = status_payload("a" * 40)
        self.assertEqual(payload["product"], PRODUCT_NAME)
        self.assertEqual(payload["schema"], 1)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["service_commit"], "a" * 40)

    def test_verify_summary_passes(self):
        message = verify_summary(True, status_payload("b" * 40))
        self.assertIn(PRODUCT_NAME, message)

    def test_verify_summary_fails_on_health(self):
        self.assertEqual(verify_summary(False, None), "API health check failed")


if __name__ == "__main__":
    unittest.main()