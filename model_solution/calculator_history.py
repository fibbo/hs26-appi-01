"""The calculator from the warmup, extended to remember its calculations.

Solution for the exercise in the "Working with Files" section.
"""

import csv
from pathlib import Path

HISTORY_FILE = Path("history.csv")


def calculate(x, y, operation):
    match operation:
        case "+":
            return x + y
        case "-":
            return x - y
        case "*":
            return x * y
        case "/":
            if y == 0:
                raise ValueError("Cannot divide by 0.")
            return x / y
    raise ValueError(f"{operation} is not a valid operation.")


def show_history(count=5):
    if not HISTORY_FILE.exists():
        print("No calculations yet.")
        return
    with open(HISTORY_FILE, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    print("Last calculations:")
    for row in rows[-count:]:
        print(f"  {row['first']} {row['operation']} {row['second']} = {row['result']}")


def save_to_history(x, operation, y, result):
    is_new_file = not HISTORY_FILE.exists()
    with open(HISTORY_FILE, "a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if is_new_file:
            writer.writerow(["first", "operation", "second", "result"])
        writer.writerow([x, operation, y, result])


def main():
    show_history()
    while True:
        try:
            x = float(input("Enter the first number: "))
            y = float(input("Enter the second number: "))
            operation = input("Select the operation (+ - / *): ")
            result = calculate(x, y, operation)
            print(result)
            save_to_history(x, operation, y, result)
        except ValueError as e:
            print(e)

        if input("Do you want to do another calculation? (yes/no)?: ") == "no":
            break


if __name__ == "__main__":
    main()
