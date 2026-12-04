import argparse
import random
import tomllib
from pathlib import Path

import questionary
from rich.console import Console
from rich.markup import escape
from rich.syntax import Syntax

QUESTIONS_FILE = Path(__file__).with_name("quiz_questions.toml")

console = Console()


def load_questions(path):
    with open(path, "rb") as f:
        questions = tomllib.load(f)["questions"]

    for q in questions:
        answers = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
        for answer in answers:
            if answer not in q["choices"]:
                raise ValueError(
                    f"Slide {q['slide']}: answer {answer!r} is not one of the choices"
                )
    return questions


def ask(question, number, total):
    console.print()
    console.rule(f"Question {number}/{total}  (slide {question['slide']})")
    if "code" in question:
        language = question.get("language", "python")
        console.print(Syntax(question["code"].strip(), language, theme="monokai"))

    choices = random.sample(question["choices"], len(question["choices"]))
    if isinstance(question["answer"], list):
        given = questionary.checkbox(
            question["question"] + " (select all that apply)",
            choices=choices,
            validate=lambda selected: bool(selected) or "Select at least one answer",
        ).ask()
        correct = given is not None and set(given) == set(question["answer"])
        solution = question["answer"]
    else:
        given = questionary.select(question["question"], choices=choices).ask()
        correct = given == question["answer"]
        solution = [question["answer"]]

    if given is None:
        return None

    if correct:
        console.print("[bold green]Correct![/]")
    else:
        console.print("[bold red]Wrong.[/] The correct answer:")
        for answer in solution:
            console.print(f"  [bold]• {escape(answer)}[/]")
    console.print(f"[dim]{escape(question['explanation'])}[/]")
    return correct


def main():
    parser = argparse.ArgumentParser(description="Quiz about the course slides")
    parser.add_argument(
        "-n", "--count", type=int, help="number of questions (default: all)"
    )
    args = parser.parse_args()

    questions = load_questions(QUESTIONS_FILE)
    questions = random.sample(
        questions, min(args.count or len(questions), len(questions))
    )

    score = 0
    asked = 0
    for number, question in enumerate(questions, start=1):
        result = ask(question, number, len(questions))
        if result is None:
            break
        asked += 1
        score += result

    console.print()
    console.rule()
    console.print(f"[bold]Your score: {score}/{asked}[/]")


if __name__ == "__main__":
    main()
