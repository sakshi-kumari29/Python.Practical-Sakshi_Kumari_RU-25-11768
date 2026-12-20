"""
Name: Your Name
Roll Number: Your Roll Number
Unit: 2
Question Number: 2.2
"""

operations = 0

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def fibonacci(n):
    if n <= 0:
        return []
    if n == 1:
        return [0]
    values = fibonacci(n - 1)
    values.append(values[-1] + (values[-2] if len(values) > 1 else 1))
    return values

def list_sum(values):
    if not values:
        return 0
    return values[0] + list_sum(values[1:])

def binary_search(values, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    return "Hello " + name

def show_details(name, course):
    return name + " studies " + course

def clean_data(numbers):
    positive = list(filter(lambda x: x >= 0, numbers))
    even = list(filter(lambda x: x % 2 == 0, positive))
    squared = list(map(lambda x: x * x, even))
    return positive, even, squared

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive sum")
    print("4. Binary search  5. Arguments and scope  6. Data pipeline  0. Exit")
    choice = input("Choose: ")

    if choice == "0":
        break
    operations += 1

    if choice == "1":
        count = int(input("How many terms? "))
        print(fibonacci(count))
    elif choice == "2":
        number = int(input("Enter a non-negative number: "))
        if number < 0:
            print("Please enter a non-negative number.")
        else:
            print("Factorial:", factorial(number))
    elif choice == "3":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        print("Sum:", list_sum(nums))
    elif choice == "4":
        nums = sorted(list(map(int, input("Enter sorted numbers: ").split())))
        target = int(input("Number to search: "))
        print("Index:", binary_search(nums, target, 0, len(nums) - 1))
    elif choice == "5":
        print(greet())
        name = input("Name: ")
        course = input("Course: ")
        print(show_details(name=name, course=course))
        print("Global operation count:", operations)
    elif choice == "6":
        nums = list(map(int, input("Enter numbers separated by spaces: ").split()))
        positive, even, squared = clean_data(nums)
        discounted = list(map(lambda x: round(x * 0.9, 2), positive))
        print("Non-negative:", positive)
        print("Even numbers:", even)
        print("Squared evens:", squared)
        print("10% discounted values:", discounted)
    else:
        print("Invalid choice")
