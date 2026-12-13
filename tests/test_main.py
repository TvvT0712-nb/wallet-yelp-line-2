import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import main


class EntryTest(unittest.TestCase):
    def test_winner_form(self):
        line = main.best_line()
        self.assertLessEqual(len(line), 199)
        self.assertNotIn("\n", line)
        self.assertIn("★", line)

    def test_all_candidates_valid(self):
        for candidate in main.CANDIDATES:
            self.assertLessEqual(len(candidate), 199)
            self.assertNotIn("\n", candidate)

    def test_ranked_deterministic(self):
        self.assertEqual(main.ranked(), main.ranked())
        self.assertEqual(main.ranked()[0], main.best_line())

    def test_writes_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                main.main()
                written = (Path(tmp) / "entry.txt").read_text(
                    encoding="utf-8")
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]
        self.assertEqual(written, main.best_line())


if __name__ == "__main__":
    unittest.main()
