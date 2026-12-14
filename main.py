import mymath


def show_menu():
    print("\n===== MYMATH MENU =====")
    print("1 - Factorial of a number")
    print("2 - Check if a number is prime")
    print("3 - Reverse a number")
    print("4 - Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")

        if choice == "4":
            print("Exiting program. Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select 1-4.")
            continue

        try:
            n = int(input("Enter an integer: "))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if choice == "1":
            result = mymath.factorial(n)
            if result is None:
                print("Factorial is not defined for negative numbers.")
            else:
                print(f"Factorial of {n} is {result}")
        elif choice == "2":
            if mymath.is_prime(n):
                print(f"{n} is a prime number.")
            else:
                print(f"{n} is not a prime number.")
        elif choice == "3":
            print(f"Reverse of {n} is {mymath.reverse_number(n)}")


if __name__ == "__main__":
    main()
