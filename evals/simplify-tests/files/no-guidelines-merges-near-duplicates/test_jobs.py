import unittest

from jobs import clamp_priority


class ClampPriorityTest(unittest.TestCase):
    def test_clamps_zero_to_one(self):
        self.assertEqual(clamp_priority(0), 1)

    def test_clamps_negative_to_one(self):
        self.assertEqual(clamp_priority(-5), 1)

    def test_clamps_eleven_to_ten(self):
        self.assertEqual(clamp_priority(11), 10)

    def test_clamps_hundred_to_ten(self):
        self.assertEqual(clamp_priority(100), 10)

    def test_keeps_value_in_range(self):
        self.assertEqual(clamp_priority(5), 5)

    def test_is_callable(self):
        self.assertTrue(callable(clamp_priority))


if __name__ == "__main__":
    unittest.main()
