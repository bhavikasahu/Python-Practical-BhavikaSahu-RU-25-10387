# Name: Bhavika Sahu | Roll No: RU-25-10387 | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""
    pass

history = []

def calculate(choice, a, b=None):
    if choice == "1":
        return a + b, f"{a} + {b}"
    elif choice == "2":
        return a - b, f"{a} - {b}"
    elif choice == "3":
        return a * b, f"{a} * {b}"
    elif choice == "4":
        return a / b, f"{a} / {b}"
    elif choice == "5":
        return a ** b, f"{a} ** {b}"
    elif choice == "6":
        if a < 0:
            raise NegativeSqrtError("Square root is not defined for a negative real number.")
        return math.sqrt(a), f"sqrt({a})"
    elif choice == "7":
        return math.log(a), f"log({a})"
    elif choice == "8":
        return math.sin(math.radians(a)), f"sin({a} degrees)"
    elif choice == "9":
        return math.cos(math.radians(a)), f"cos({a} degrees)"
    elif choice == "10":
        return math.tan(math.radians(a)), f"tan({a} degrees)"
    raise ValueError("Unknown operation")

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power 6.Sqrt 7.Log 8.Sin 9.Cos 10.Tan 11.History 0.Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break
    if choice == "11":
        print("Calculation history:")
        for item in history:
            print(item)
        continue
    status = "Calculation not completed"
    try:
        if choice not in [str(i) for i in range(1, 11)]:
            raise ValueError("Please choose an operation from 1 to 11.")
        a = float(input("Enter first number: "))
        b = None
        if choice in ("1", "2", "3", "4", "5"):
            b = float(input("Enter second number: "))
        result, expression = calculate(choice, a, b)
        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: division by zero is not allowed.")
    except OverflowError as error:
        print("Overflow error:", error)
    except NegativeSqrtError as error:
        print("Calculation error:", error)
    else:
        print("Result:", result)
        history.append(f"{expression} = {result}")
        status = "Calculation saved successfully"
    finally:
        print("Audit status:", status)
