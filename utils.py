import json
import os
from pathlib import Path

from quiz import Quiz
from user import User


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
QUIZZES_FILE = DATA_DIR / "quizzes.json"
USERS_FILE = DATA_DIR / "users.json"


def ensure_data_dir():
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def load_json(path, default):
    if not path.exists():
        return default
    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        print(f"Error loading {path.name}: {error}")
        return default


def load_data():
    ensure_data_dir()
    quiz_data = load_json(QUIZZES_FILE, [])
    user_data = load_json(USERS_FILE, [])
    return (
        [Quiz.from_dict(item) for item in quiz_data],
        [User.from_dict(item) for item in user_data],
    )


def save_json(path, data):
    ensure_data_dir()
    try:
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
    except OSError as error:
        print(f"Error saving {path.name}: {error}")


def save_data(quizzes, users=None):
    save_json(QUIZZES_FILE, [quiz.to_dict() for quiz in quizzes])
    if users is not None:
        save_json(USERS_FILE, [user.to_dict() for user in users])


def add_quiz(quizzes, quiz):
    if any(item.title.lower() == quiz.title.lower() for item in quizzes):
        raise ValueError("A quiz with this title already exists")
    quiz.quiz_id = str(max([int(item.quiz_id) for item in quizzes if item.quiz_id and item.quiz_id.isdigit()] or [0]) + 1)
    quizzes.append(quiz)


def get_quiz(quizzes, quiz_id):
    return next((quiz for quiz in quizzes if quiz.quiz_id == str(quiz_id)), None)


def list_quizzes(quizzes):
    return list(quizzes)


def search_quizzes(quizzes, search_term):
    term = search_term.lower()
    return [quiz for quiz in quizzes if term in quiz.title.lower()]
