import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import utils
from quiz import Quiz


class UtilsTests(unittest.TestCase):
    def test_add_quiz_rejects_duplicate_title(self):
        quizzes = [Quiz("Python", [], "1")]
        with self.assertRaises(ValueError):
            utils.add_quiz(quizzes, Quiz("python", []))

    def test_search_quizzes(self):
        quizzes = [Quiz("Python Basics"), Quiz("Math")]
        matches = utils.search_quizzes(quizzes, "python")
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0].title, "Python Basics")


if __name__ == "__main__":
    unittest.main()
