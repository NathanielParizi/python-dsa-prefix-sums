import unittest

from solution import count_subarrays


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(count_subarrays([1, -1, 1], 1), 3)

    def test_case_2(self):
        self.assertEqual(count_subarrays([0, 0], 0), 3)
        self.assertEqual(count_subarrays([], 0), 0)


if __name__ == "__main__":
    unittest.main()
