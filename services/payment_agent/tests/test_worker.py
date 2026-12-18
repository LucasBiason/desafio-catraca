import json
import unittest
from unittest.mock import MagicMock, patch
from urllib.request import Request

from worker import Client, PROFILES


class ClientTests(unittest.TestCase):
    def setUp(self):
        self.url = "http://backend:8000/internal/payments/jobs"
        self.environment = patch.dict(
            "os.environ",
            {"PAYMENT_JOBS_URL": self.url, "PAYMENT_SERVICE_TOKEN": "fixture"},
        )
        self.environment.start()
        self.addCleanup(self.environment.stop)

    @patch("worker.urlopen")
    def test_poll_returns_pending_jobs(self, request):
        response = MagicMock()
        response.read.return_value = b'[{"jobId":"job-1","profile":"fast_accept"}]'
        request.return_value.__enter__.return_value = response

        jobs = Client().poll()

        self.assertEqual(jobs, [{"jobId": "job-1", "profile": "fast_accept"}])
        sent = request.call_args.args[0]
        self.assertIsInstance(sent, Request)
        self.assertEqual(sent.full_url, self.url)
        self.assertEqual(sent.get_method(), "GET")

    @patch("worker.urlopen")
    def test_deliver_projects_only_payment_outcome(self, request):
        for profile, expected in PROFILES.items():
            with self.subTest(profile=profile):
                Client().deliver({"jobId": "job-1", "profile": profile})
                sent = request.call_args.args[0]
                self.assertEqual(sent.full_url, self.url + "/job-1/result")
                self.assertEqual(sent.get_method(), "POST")
                self.assertEqual(json.loads(sent.data), {"outcome": expected})

    def test_invalid_profile_is_rejected(self):
        with self.assertRaises(KeyError):
            Client().deliver({"jobId": "job-1", "profile": "unknown"})


if __name__ == "__main__":
    unittest.main()
