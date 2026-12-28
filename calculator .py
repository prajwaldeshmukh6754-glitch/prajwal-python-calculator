
print("Welcome to Calculator!")

# Calculator Functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# Number Input Validation

def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number!")


# Unit Converter Function

def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Kilometers to Miles")
    print("2. Celsius to Fahrenheit")
    print("3. Kilograms to Pounds")

    unit = input("Choose conversion: ")

    if unit == "1":
        km = read_number("Enter kilometers: ")
        print("Miles =", km * 0.621371)

    elif unit == "2":
        c = read_number("Enter Celsius: ")
        print("Fahrenheit =", (c * 9 / 5) + 32)

    elif unit == "3":
        kg = read_number("Enter kilograms: ")
        print("Pounds =", kg * 2.20462)

    else:
        print("Invalid choice!")


# Main Calculator Program

while True:

    print("\n===== Welcome to Calculator =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Unit Converter")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "6":
        print("Thank you for using Calculator!")
        break

    elif choice in ["1", "2", "3", "4"]:

        num1 = read_number("Enter first number: ")
        num2 = read_number("Enter second number: ")

        if choice == "1":
            print("Addition =", add(num1, num2))

        elif choice == "2":
            print("Subtraction =", subtract(num1, num2))

        elif choice == "3":
            print("Multiplication =", multiply(num1, num2))

        elif choice == "4":
            print("Division =", divide(num1, num2))

    elif choice == "5":
        unit_converter()

    else:
        print("Invalid choice! Please try again.")
