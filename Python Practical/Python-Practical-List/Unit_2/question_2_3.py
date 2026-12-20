"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 2
Question Number: 2.3
"""

import math

class NegativeSqrtError(Exception):
    pass

history = []

while True:
    print("\n--- Scientific Calculator ---")
    print("1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
    print("6.Square root 7.Log 8.Sin 9.Cos 0.Exit")
    choice = input("Choose: ")

    if choice == "0":
        break

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("First number: "))
            b = float(input("Second number: "))
            if choice == "1":
                answer = a + b
            elif choice == "2":
                answer = a - b
            elif choice == "3":
                answer = a * b
            elif choice == "4":
                answer = a / b
            else:
                answer = a ** b
        elif choice == "6":
            a = float(input("Number: "))
            if a < 0:
                raise NegativeSqrtError("Cannot find square root of a negative number")
            answer = math.sqrt(a)
        elif choice == "7":
            a = float(input("Number: "))
            answer = math.log(a)
        elif choice == "8":
            a = float(input("Angle in degrees: "))
            answer = math.sin(math.radians(a))
        elif choice == "9":
            a = float(input("Angle in degrees: "))
            answer = math.cos(math.radians(a))
        else:
            print("Invalid choice")
            continue

    except ValueError:
        print("Please enter valid numeric values.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")
    except OverflowError:
        print("The result is too large.")
    except (NegativeSqrtError, ValueError) as error:
        print("Error:", error)
    else:
        print("Result:", answer)
        history.append((choice, answer))
    finally:
        print("Calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
