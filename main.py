# Q3. Main program: main.py
# Imports the mymath module and calls its functions based on the user's choice.

import mymath


def show_menu():
    print("\n===== MYMATH MENU =====")
    print("1. Factorial of a number")
    print("2. Check if a number is prime")
    print("3. Reverse a number")
    print("4. Check if a number is a palindrome")
    print("5. Exit")


while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Goodbye!")
        break

    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice. Please enter a number from 1 to 5.")
        continue

    try:
        num = int(input("Enter an integer: "))
    except ValueError:
        print("Invalid input. Please enter a whole number.")
        continue

    if choice == "1":
        result = mymath.factorial(num)
        if result is None:
            print("Factorial is not defined for negative numbers.")
        else:
            print(f"Factorial of {num} is {result}")
    elif choice == "2":
        if mymath.is_prime(num):
            print(f"{num} is a prime number.")
        else:
            print(f"{num} is not a prime number.")
    elif choice == "3":
        print(f"Reverse of {num} is {mymath.reverse_number(num)}")
    elif choice == "4":
        if mymath.is_palindrome(num):
            print(f"{num} is a palindrome.")
        else:
            print(f"{num} is not a palindrome.")
