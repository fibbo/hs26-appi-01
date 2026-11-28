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


def main():
    while True:
        x = read_number("Enter the first number: ")
        y = read_number("Enter the second number: ")
        operation = input(f"Select the operation ({' '.join(OPERATIONS)}): ")
        try:
            if operation not in OPERATIONS:
                raise ValueError(f"{operation} is not a valid operation.")
            print(OPERATIONS[operation](x, y))
        except (ValueError, ZeroDivisionError) as e:
            print(e)

        if input(
            "Do you want to do another calculation? (yes/no)?: "
        ).strip().lower() in ("no", "n"):
            break


if __name__ == "__main__":
    main()
