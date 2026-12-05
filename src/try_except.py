try:
    number = float(input("Enter a number: "))
    print(5 / number)
except ValueError as e:
    print("That is not a number:", e)
except ZeroDivisionError as e:
    print("Cannot divide by zero.", e)
