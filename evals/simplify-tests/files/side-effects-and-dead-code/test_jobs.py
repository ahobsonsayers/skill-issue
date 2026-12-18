import os
import tempfile
import unittest
from unittest import mock

from jobs import DEFAULT_PRIORITY, JobStore


def make_store(directory):
    return JobStore(directory)


def make_mock_store():
    return mock.Mock()


class JobStoreTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_add_returns_job(self):
        store = make_store(self.tmp.name)
        job = store.add("JOB-001")
        self.assertEqual(job.job_id, "JOB-001")
        self.assertEqual(job.status, "queued")
        self.assertEqual(job.priority, 5)

    def test_add_returns_job_again(self):
        store = make_store(self.tmp.name)
        job = store.add("JOB-001")
        self.assertEqual(job.job_id, "JOB-001")
        self.assertEqual(job.status, "queued")
        self.assertEqual(job.priority, 5)

    def test_cancel_sets_status(self):
        store = make_store(self.tmp.name)
        store.add("JOB-001")
        self.assertEqual(store.cancel("JOB-001").status, "cancelled")

    def test_cancel_unknown_job_raises(self):
        store = make_store(self.tmp.name)
        with self.assertRaises(KeyError):
            store.cancel("JOB-404")

    def test_cancel_unknown_job_leaves_other_jobs_untouched(self):
        store = make_store(self.tmp.name)
        store.add("JOB-001")
        store.add("JOB-002")
        with self.assertRaises(KeyError):
            store.cancel("JOB-404")
        self.assertEqual(store.jobs["JOB-001"].status, "queued")
        self.assertEqual(store.jobs["JOB-002"].status, "queued")

    def test_purge_removes_file_from_disk(self):
        store = make_store(self.tmp.name)
        store.add("JOB-001")
        path = os.path.join(self.tmp.name, "JOB-001.json")
        self.assertTrue(os.path.exists(path))
        store.purge("JOB-001")
        self.assertFalse(os.path.exists(path))

    # Make sure the mock works
    def test_mock_store_returns_job(self):
        store = make_mock_store()
        store.add.return_value = "x"
        self.assertEqual(store.add("JOB-001"), "x")

    def test_add_without_assertion(self):
        store = make_store(self.tmp.name)
        store.add("JOB-009")

    def test_default_priority_constant(self):
        self.assertEqual(DEFAULT_PRIORITY, 5)


if __name__ == "__main__":
    unittest.main()
