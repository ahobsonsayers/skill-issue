import unittest
from unittest import mock

from jobs import JobStore


class JobStoreTest(unittest.TestCase):
    def test_add_stores_status(self):
        store = JobStore()
        store.add("JOB-001", "queued")
        self.assertEqual(store.jobs["JOB-001"], "queued")

    def test_add_stores_status_again(self):
        store = JobStore()
        store.add("JOB-001", "queued")
        self.assertEqual(store.jobs["JOB-001"], "queued")

    def test_cancel_sets_status(self):
        store = JobStore()
        store.add("JOB-001", "queued")
        store.cancel("JOB-001")
        self.assertEqual(store.jobs["JOB-001"], "cancelled")

    def test_cancel_unknown_job_raises(self):
        store = JobStore()
        with self.assertRaises(KeyError):
            store.cancel("JOB-404")

    def test_mocked_cancel_returns_value(self):
        store = mock.Mock()
        store.cancel.return_value = "cancelled"
        self.assertEqual(store.cancel("JOB-001"), "cancelled")

    def test_add_without_assertion(self):
        store = JobStore()
        store.add("JOB-009", "queued")

    def test_store_is_a_job_store(self):
        self.assertIsInstance(JobStore(), JobStore)


if __name__ == "__main__":
    unittest.main()
