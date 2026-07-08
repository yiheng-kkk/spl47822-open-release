import unittest

from spl47822_open.metrics import oriented_delta, summarize_values


class MetricsTest(unittest.TestCase):
    def test_summarize_values_uses_sample_standard_deviation(self):
        summary = summarize_values([0.0229, 0.0232, 0.0240])
        self.assertEqual(round(summary.mean, 4), 0.0234)
        self.assertEqual(round(summary.std, 4), 0.0006)
        self.assertEqual(round(summary.value_range, 4), 0.0011)

    def test_oriented_delta_lower_is_baseline_minus_selected(self):
        self.assertEqual(round(oriented_delta(0.0233, 0.0201, "lower"), 4), 0.0032)

    def test_oriented_delta_higher_is_selected_minus_baseline(self):
        self.assertEqual(round(oriented_delta(0.1111, 1.0, "higher"), 4), 0.8889)


if __name__ == "__main__":
    unittest.main()
