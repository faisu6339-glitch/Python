import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

def power(a, b):
    return a ** b

def square_root(a):
    return math.sqrt(a)

def modulus(a, b):
    return a % b

def calculator():
    while True:
        print("\n=== Calculator ===")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Power")
        print("6. Square Root")
        print("7. Modulus")
        print("8. Exit")

        choice = input("Enter choice (1-8): ")

        if choice == "8":
            print("Exiting the calculator. Goodbye!")
            break

        if choice in ['1','2','3','4','5','7']:
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue

            if choice == '1':
                print(f"Result: {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {multiply(num1, num2)}")
            elif choice == '4':
                if num2 == 0:
                    print("Error: Division by zero is not allowed.")
                else:
                    print(f"Result: {divide(num1, num2)}")
            elif choice == '5':
                print(f"Result: {power(num1, num2)}")
            elif choice == '7':
                print(f"Result: {modulus(num1, num2)}")

        elif choice == '6':  # Square root takes only one number
            try:
                num1 = float(input("Enter a number: "))
                if num1 < 0:
                    print("Error: Cannot compute square root of a negative number.")
                else:
                    print(f"Result: {square_root(num1)}")
            except ValueError:
                print("Invalid input. Please enter a number.")

        else:
            print("Invalid Input")

# Run calculator
calculator()
