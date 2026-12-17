# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 2
# Question Number: 2.3

import math

class NegativeSqrtError(Exception):
    """Raised when a negative number is passed to square root."""

history = []

def calculate():
    print("\n1.Add  2.Subtract  3.Multiply  4.Divide")
    print("5.Power  6.Square root  7.Logarithm  8.Sine  9.Cosine")
    choice = input("Choose operation: ")

    try:
        if choice in {"6", "7", "8", "9"}:
            x = float(input("Enter number: "))
            if choice == "6":
                if x < 0:
                    raise NegativeSqrtError("Square root of a negative number is not real.")
                result = math.sqrt(x)
                expression = f"sqrt({x})"
            elif choice == "7":
                result = math.log(x)  # ValueError for x <= 0
                expression = f"log({x})"
            elif choice == "8":
                result = math.sin(math.radians(x))
                expression = f"sin({x} degrees)"
            else:
                result = math.cos(math.radians(x))
                expression = f"cos({x} degrees)"
        elif choice in {"1", "2", "3", "4", "5"}:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            if choice == "1":
                result, expression = x + y, f"{x} + {y}"
            elif choice == "2":
                result, expression = x - y, f"{x} - {y}"
            elif choice == "3":
                result, expression = x * y, f"{x} * {y}"
            elif choice == "4":
                result, expression = x / y, f"{x} / {y}"
            else:
                result, expression = x ** y, f"{x} ** {y}"
        else:
            print("Invalid operation.")
            return

    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError:
        print("Error: Result is too large.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    else:
        print("Result:", result)
        history.append({"expression": expression, "result": result})
    finally:
        print("Audit status: Calculation attempt completed.")

while True:
    calculate()
    again = input("\nCalculate again? (y/n): ").lower()
    if again != "y":
        break

print("\n----- VALID CALCULATION HISTORY -----")
for item in history:
    print(item["expression"], "=", item["result"])
