from quiz import Quiz
from user import User
from utils import (
    add_quiz,
    get_quiz,
    list_quizzes,
    load_data,
    save_data,
    search_quizzes,
)


def prompt_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum <= value <= maximum:
                return value
            print(f"Please enter a number from {minimum} to {maximum}.")
        except ValueError:
            print("Please enter a valid number.")


def get_valid_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def create_quiz(quizzes):
    title = get_valid_text("Enter quiz title: ")
    questions = []

    count = prompt_int("Enter number of questions: ", 1, 100)
    for index in range(count):
        print(f"\nQuestion {index + 1}")
        prompt = get_valid_text("Question text: ")
        options = []
        for option_number in range(1, 5):
            options.append(get_valid_text(f"Option {option_number}: "))
        answer = prompt_int("Correct option number (1-4): ", 1, 4)
        questions.append(
            {
                "prompt": prompt,
                "options": options,
                "answer": answer - 1,
            }
        )

    quiz = Quiz(title=title, questions=questions)
    add_quiz(quizzes, quiz)
    save_data(quizzes)
    print("Quiz created successfully.")


def take_quiz(quizzes, users):
    if not quizzes:
        print("No quizzes available.")
        return

    print("\nAvailable quizzes:")
    for index, quiz in enumerate(quizzes, start=1):
        print(f"{index}. {quiz.title}")

    selection = prompt_int("Select a quiz: ", 1, len(quizzes))
    quiz = quizzes[selection - 1]
    score = quiz.take()
    print(f"Quiz completed. Score: {score}/{len(quiz.questions)}")

    username = get_valid_text("Enter username to save your score: ")
    user = next((item for item in users if item.username == username), None)
    if user is None:
        password = get_valid_text("Create a password: ")
        user = User(username, password)
        users.append(user)
    user.add_score(quiz.title, score)
    save_data(quizzes, users)


def view_all_quizzes(quizzes):
    if not quizzes:
        print("No quizzes available.")
        return

    print("\nAll quizzes:")
    for quiz in quizzes:
        print(f"- {quiz.title} ({len(quiz.questions)} questions)")


def search_for_quizzes(quizzes):
    term = get_valid_text("Enter a search term: ")
    matches = search_quizzes(quizzes, term)
    if not matches:
        print("No matching quizzes found.")
        return

    print("\nMatching quizzes:")
    for quiz in matches:
        print(f"- {quiz.title}")


def main():
    quizzes, users = load_data()
    while True:
        print(
            "\nQuiz Application\n"
            "1. Create quiz\n"
            "2. Take quiz\n"
            "3. View all quizzes\n"
            "4. Search for quizzes\n"
            "5. Exit"
        )
        choice = prompt_int("Choose an option: ", 1, 5)

        if choice == 1:
            create_quiz(quizzes)
        elif choice == 2:
            take_quiz(quizzes, users)
        elif choice == 3:
            view_all_quizzes(quizzes)
        elif choice == 4:
            search_for_quizzes(quizzes)
        else:
            print("Goodbye")
            return


if __name__ == "__main__":
    main()
