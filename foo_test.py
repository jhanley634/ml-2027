import unittest


class FooTest(unittest.TestCase):
    def test_sum(self) -> None:
        self.assertEqual(5, sum((2, 3)))
