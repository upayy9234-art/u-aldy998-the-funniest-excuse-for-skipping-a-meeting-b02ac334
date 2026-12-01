"""Local tests for the meeting-excuse entry.

Run with: python3 -m unittest test_main -v
"""

import unittest

import main


class TestEntry(unittest.TestCase):
    def test_every_candidate_passes_the_gate(self):
        for line in main.CANDIDATES:
            self.assertEqual(main.validate(line), line)
            self.assertLessEqual(len(line), 140)
            self.assertNotIn("\n", line)

    def test_winner_is_an_excuse(self):
        winner = main.choose_line()
        self.assertTrue(
            any(marker in winner.lower() for marker in main.EXCUSE_MARKERS)
        )

    def test_winner_is_deterministic(self):
        self.assertEqual(main.choose_line(), main.choose_line())

    def test_winner_scores_above_the_rest(self):
        winner = main.choose_line()
        for line in main.CANDIDATES:
            if line != winner:
                self.assertGreaterEqual(main.score(winner), main.score(line))

    def test_validate_rejects_bad_lines(self):
        with self.assertRaises(ValueError):
            main.validate("   ")
        with self.assertRaises(ValueError):
            main.validate("two\nlines")
        with self.assertRaises(ValueError):
            main.validate("x" * 141)


if __name__ == "__main__":
    unittest.main()
