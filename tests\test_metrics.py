import unittest

from llm_eval.metrics import exact_match, numeric_match, pass_at_k


class TestMetrics(unittest.TestCase):
    def test_exact_match_normalizes_text(self):
        self.assertTrue(exact_match('Hello, World!', 'hello world'))
        self.assertFalse(exact_match('hello world', 'goodbye world'))

    def test_numeric_match_tolerance(self):
        self.assertTrue(numeric_match('3.14159', '3.14', tolerance=0.01))
        self.assertFalse(numeric_match('3.14159', '3.2', tolerance=0.01))

    def test_pass_at_k_bounds(self):
        self.assertEqual(pass_at_k(10, 0, 1), 0.0)
        self.assertEqual(pass_at_k(10, 10, 1), 1.0)
        self.assertGreater(pass_at_k(10, 2, 5), 0.0)


if __name__ == '__main__':
    unittest.main()
