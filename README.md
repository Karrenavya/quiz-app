# Quiz Application

A console-based Python application for creating, taking, viewing, and searching quizzes. Quiz and user data are stored in JSON files.

## Requirements

- Python 3.10 or newer

## Run

```powershell
python main.py
```

Run the command from the `src` directory.

## Test

```powershell
python -m unittest discover -s tests -v
```

## Project Structure

```text
quiz-app/
|-- src/
|   |-- main.py
|   |-- quiz.py
|   |-- user.py
|   `-- utils.py
|-- data/
|   |-- quizzes.json
|   `-- users.json
|-- tests/
|   |-- test_quiz.py
|   `-- test_utils.py
`-- README.md
```
