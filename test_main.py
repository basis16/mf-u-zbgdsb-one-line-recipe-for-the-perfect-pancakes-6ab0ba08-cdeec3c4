"""Tests for the one-line pancake recipe entry."""

import os
import tempfile
import unittest

from main import LINE, main


class TestLine(unittest.TestCase):
    def test_length_within_gate(self):
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 200)
        self.assertEqual(len(LINE), 200)

    def test_one_line_one_sentence(self):
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.endswith("."))
        # Exactly one sentence-ending period (the final one); "1/2" has none.
        self.assertEqual(LINE.count("."), 1)

    def test_ratio_and_leavening(self):
        self.assertIn("200g flour", LINE)
        self.assertIn("250ml buttermilk", LINE)
        self.assertIn("2 tsp baking powder", LINE)
        self.assertIn("1/2 tsp soda", LINE)
        # Seasoning is measured too, so nothing has to be guessed.
        self.assertIn("3g salt", LINE)
        self.assertIn("12g sugar", LINE)

    def test_rest_heat_and_bubble_cue(self):
        self.assertIn("rest 10min", LINE)
        self.assertIn("medium heat", LINE)
        self.assertIn("bubbles pop", LINE)
        # The second side is timed after the flip.
        self.assertIn("flip, 1 min", LINE)

    def test_memorable_trick(self):
        # Batter rests first, then the whipped white is folded in last so
        # its air survives to the pan; the batter itself stays lumpy.
        self.assertIn("till lumpy", LINE)
        self.assertIn("fold in whipped white", LINE)
        self.assertLess(LINE.index("rest 10min"), LINE.index("fold in"))

    def test_main_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "out", "entry.txt")
            main(path)
            with open(path, encoding="utf-8") as handle:
                written = handle.read()
        self.assertEqual(written, LINE + "\n")
        self.assertEqual(len(written.strip()), 200)


if __name__ == "__main__":
    unittest.main()
