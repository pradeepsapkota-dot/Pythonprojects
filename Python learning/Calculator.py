history = []
last_result = None

# Functions
def add(x, y):
    result = x + y
    history.append(f"{x} + {y} = {result}")
    return result

def subtract(x, y):
    result = x - y
    history.append(f"{x} - {y} = {result}")
    return result

def multiply(x, y):
    result = x * y
    history.append(f"{x} * {y} = {result}")
    return result

def divide(x, y):
    if y == 0:
        print("Error: Division by zero is not allowed.")
        return None
    result = x / y
    history.append(f"{x} / {y} = {result}")
    return result

def power(x, y):
    result = x ** y
    history.append(f"{x} ** {y} = {result}")
    return result

def square(x):
    result = x ** 2
    history.append(f"{x} ** 2 = {result}")
    return result

# Dictionary mapping menu choice to function
operations = {
    1: add,
    2: subtract,
    3: multiply,
    4: divide,
    5: power,
    6: square
}

# Input helpers
def get_two_numbers():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        return num1, num2
    except ValueError:
        print("Invalid input. Please enter valid numbers.")
        return None, None

def get_one_number():
    try:
        return float(input("Enter number: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return None

# Menu
def show_menu():
    print("\n--- Calculator ---")
    print("1. ADD")
    print("2. SUBTRACT")
    print("3. MULTIPLY")
    print("4. DIVIDE")
    print("5. POWER")
    print("6. SQUARE")
    print("7. Show history")
    print("8. Clear history")
    print("9. Use last result")
    print("10. EXIT")

# Perform operation using dictionary
def perform_operation(choice, num1, num2=None):
    func = operations.get(choice)
    if func is None:
        print("Invalid operation")
        return None
    if choice == 6:  # Square only needs one argument
        return func(num1)
    return func(num1, num2)

# Main loop
while True:
    show_menu()
    try:
        choice = int(input("Enter choice (1-10): "))
    except ValueError:
        print("Invalid input. Enter a number.")
        continue

    if choice == 10:
        print("Exiting the calculator. Goodbye!")
        break
    elif choice == 8:  # Clear history
        history.clear()
        print("History cleared.")
        input("Press Enter to continue...")  # <-- pause here
    elif choice == 9:  # Use last result
        if last_result is None:
            print("No previous result available.")
            continue
        print(f"Last result: {last_result}")
        answer = input("Do you want to use the last result? (Y/n): ")
        if answer.upper() != "Y":
            continue
        try:
            print("Choose operation:")
            print("1.ADD 2.SUBTRACT 3.MULTIPLY 4.DIVIDE 5.POWER 6.SQUARE")
            new_choice = int(input("Enter choice: "))
            if new_choice == 6:
                result = perform_operation(new_choice, last_result)
            else:
                num2 = float(input("Enter second number: "))
                result = perform_operation(new_choice, last_result, num2)
            if result is not None:
                print("Result:", result)
                last_result = result
                input("Press Enter to continue...")  # <-- pause here
        except ValueError:
            print("Invalid input. Please enter valid numbers.")

    elif choice == 7:  # Show history
        if not history:
            print("No history available.")
        else:
            print("\n--- History ---")
            for record in history:
                print(record)
        input("Press Enter to continue...") # <-- pause here

    elif choice in operations:  # Choices 1-6
        if choice == 6:
            num = get_one_number()
            if num is None:
                continue
            result = perform_operation(choice, num)
        else:
            num1, num2 = get_two_numbers()
            if num1 is None or num2 is None:
                continue
            result = perform_operation(choice, num1, num2)
        if result is not None:
            print("Result:", result)
            last_result = result
            input("Press Enter to continue...")  # <-- pause here

    else:
        print("Invalid input. Please enter a number between 1 and 10.")
        input("Press Enter to continue....")