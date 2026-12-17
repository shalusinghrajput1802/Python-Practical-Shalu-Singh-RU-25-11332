# Name: Shalu Singh
# Roll Number: RU-25-11332
# Unit: 2
# Question Number: 2.2

operation_count = 0

def fibonacci(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    global operation_count
    operation_count += 1
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    global operation_count
    operation_count += 1
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def recursive_binary_search(values, target, low, high):
    global operation_count
    operation_count += 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)

def greet(name="Student", message="Welcome"):
    return f"{message}, {name}!"

def show_details(*, name, course):
    return f"Name: {name}, Course: {course}"

def clean_pipeline(numbers):
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    squared_discounted = list(map(lambda x: round((x ** 2) * 0.90, 2), evens))
    return non_negative, evens, squared_discounted

while True:
    print("\n----- RECURSIVE TOOLKIT -----")
    print("1. Fibonacci sequence")
    print("2. Factorial")
    print("3. Recursive list sum")
    print("4. Recursive binary search")
    print("5. Function arguments and scope")
    print("6. Lambda / filter / map pipeline")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("How many Fibonacci terms? "))
        if n < 0:
            print("Enter a non-negative number.")
            continue
        print([fibonacci(i) for i in range(n)])
    elif choice == "2":
        n = int(input("Enter a non-negative integer: "))
        if n < 0:
            print("Factorial is not defined here for negative integers.")
            continue
        print("Factorial:", factorial(n))
    elif choice == "3":
        values = list(map(int, input("Enter integers separated by spaces: ").split()))
        print("Recursive sum:", recursive_sum(values))
    elif choice == "4":
        values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
        target = int(input("Target value: "))
        print("Sorted list:", values)
        print("Index:", recursive_binary_search(values, target, 0, len(values) - 1))
    elif choice == "5":
        print(greet())
        print(greet("Shalu", message="Hello"))
        print(show_details(name="Shalu Singh", course="Python"))
        print("Global operation counter:", operation_count)
    elif choice == "6":
        numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
        clean, evens, transformed = clean_pipeline(numbers)
        print("After removing negatives:", clean)
        print("Even numbers:", evens)
        print("Squared values after 10% reduction:", transformed)
    elif choice == "0":
        print("Exiting toolkit.")
        break
    else:
        print("Invalid choice. Please try again.")
        continue

print("Total recursive operations executed:", operation_count)
