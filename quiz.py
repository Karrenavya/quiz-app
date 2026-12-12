class Quiz:
    def __init__(self, title, questions=None, quiz_id=None):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Quiz title cannot be empty")
        self.title = title.strip()
        self.questions = questions if questions is not None else []
        self.quiz_id = quiz_id

    def to_dict(self):
        return {
            "id": self.quiz_id,
            "title": self.title,
            "questions": self.questions,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            title=data["title"],
            questions=data.get("questions", []),
            quiz_id=data.get("id"),
        )

    def take(self):
        if not self.questions:
            raise ValueError("Quiz has no questions")

        score = 0
        for index, question in enumerate(self.questions, start=1):
            print(f"\n{index}. {question['prompt']}")
            for option_index, option in enumerate(question["options"], start=1):
                print(f"  {option_index}. {option}")

            answer = input("Your answer (1-4): ").strip()
            try:
                answer_index = int(answer) - 1
            except ValueError:
                continue

            if answer_index == question["answer"]:
                score += 1
        return score
