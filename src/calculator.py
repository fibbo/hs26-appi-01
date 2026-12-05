from pathlib import Path
import csv

HISTORY_FILE = Path("history.csv")


def add(x, y):
    return x + y


def subtract(x, y):
    return x - y


def divide(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by 0.")
    return x / y


def multiply(x, y):
    return x * y


def exponantiate(x, pow):
    return x**pow


OPERATIONS = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": exponantiate,
}


def read_number(prompt):
    while True:
        text = input(prompt)
        try:
            return float(text)
        except ValueError:
            print(f"'{text}' is not a valid number. Please try again.")


"""
- After each calculation, append a line to history.csv: first number, operation, second number, result
- If the file does not exist yet, write a header line first
- When the calculator starts, read history.csv and print the last 5 calculations
- The very first run (no history.csv yet) must work too
- Run it twice. Are your old results still there?
- Add history.csv to .gitignore, then commit and push
- Bonus: a clear command that empties the history
"""


def show_history():
    if not HISTORY_FILE.exists():
        print("No history available yet.")
        return

    with open(HISTORY_FILE, encoding="utf-8", newline="") as history_file:
        rows = csv.DictReader(history_file)
        rows = list(rows)

    count = min(5, len(rows))
    for row in rows[-count:]:
        # The calculation was 5 + 2 = 7
        print(f"{row['first']} {row['operation']} {row['second']} = {row['result']}")


def save_history(x, operation, y, result):
    is_new_file = not HISTORY_FILE.exists()
    with open(HISTORY_FILE, "a", encoding="utf-8", newline="") as history_file:
        writer = csv.writer(history_file)
        if is_new_file:
            writer.writerow(["first", "operation", "second", "result"])
        writer.writerow([x, operation, y, result])


def main():
    show_history()
    while True:
        x = read_number("Enter the first number: ")
        y = read_number("Enter the second number: ")
        operation = input(f"Select the operation ({' '.join(OPERATIONS)}): ")
        try:
            if operation not in OPERATIONS:
                raise ValueError(f"{operation} is not a valid operation.")
            result = OPERATIONS[operation](x, y)
            print(result)
            save_history(x, operation, y, result)

        except (ValueError, ZeroDivisionError) as e:
            print(e)

        if input(
            "Do you want to do another calculation? (yes/no)?: "
        ).strip().lower() in ("no", "n"):
            break


if __name__ == "__main__":
    main()
