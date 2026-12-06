# Name: KENJIMOR CELESTINO
# Section: IV-BSIT B
# Activity: P6 - Recursion Toolkit
# Date: 12-6-2026
# python3 set2/p6/p6_recursion.py

# 1. factorial
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# 2. fibonacci(n)

def fibonacci(n):
    if n <= 1:
        return 0
    if n == 2:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)


def show_fibonacci(position, n):
    if position > n:
        print()
        return
    print(fibonacci(position), end=" ")
    show_fibonacci(position + 1, n)


# 3. sum_numbers
def sum_numbers(n):
    if n <= 0:
        return 0
    return n + sum_numbers(n - 1)


# 4. search
def search(items, target):
    if len(items) == 0:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)


# main
while True:
    print("\n===== RECURSION TOOLKIT =====")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of 1 to n")
    print("4. Search a list")
    print("5. Exit")
    choice = input("Choose (1-5): ").strip()

    if choice == "1":
        try:
            n = int(input("Enter n: "))
            if n < 0:
                print("n must not be negative.")
            else:
                print(str(n) + "! =", factorial(n))
        except ValueError:
            print("Invalid input. Please type a whole number.")

    elif choice == "2":
        try:
            n = int(input("Enter n: "))
            if n < 1:
                print("n must be 1 or more.")
            else:
                print("The", str(n) + "th Fibonacci number is", fibonacci(n))
                print("First", n, "terms:", end=" ")
                show_fibonacci(1, n)
        except ValueError:
            print("Invalid input. Please type a whole number.")

    elif choice == "3":
        try:
            n = int(input("Enter n: "))
            print("Sum of 1 to", n, "=", sum_numbers(n))
        except ValueError:
            print("Invalid input. Please type a whole number.")

    elif choice == "4":
        try:
            text = input("Enter numbers separated by spaces: ")
            items = []
            for word in text.split():
                items.append(int(word))
            target = int(input("Enter the number to search for: "))
            print(search(items, target))
        except ValueError:
            print("Invalid input. Please type whole numbers only.")

    elif choice == "5":
        print("jjjk says: Goodbye!")
        break

    else:
        print("Invalid choice. Please type 1 to 5.")