import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from quiz import Quiz


class QuizTests(unittest.TestCase):
    def setUp(self):
        self.quiz = Quiz(
            "General Knowledge",
            [
                {
                    "prompt": "What is 2 + 2?",
                    "options": ["3", "4", "5", "6"],
                    "answer": 1,
                }
            ],
        )

    def test_take_quiz_correct_answer(self):
        with patch("builtins.input", return_value="2"):
            self.assertEqual(self.quiz.take(), 1)

    def test_take_quiz_wrong_answer(self):
        with patch("builtins.input", return_value="1"):
            self.assertEqual(self.quiz.take(), 0)

    def test_empty_title_rejected(self):
        with self.assertRaises(ValueError):
            Quiz(" ")


if __name__ == "__main__":
    unittest.main()
