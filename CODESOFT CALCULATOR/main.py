print("===== SIMPLE CALCULATOR =====")

# Take first number
num1 = float(input("Enter first number: "))

# Take second number
num2 = float(input("Enter second number: "))

# Ask for operation
print("\nChoose operation:")
print("+ for Addition")
print("- for Subtraction")
print("* for Multiplication")
print("/ for Division")

choice = input("Enter operation (+, -, *, /): ")

# Perform calculation
if choice == "+":
    result = num1 + num2
    print("Result:", result)

elif choice == "-":
    result = num1 - num2
    print("Result:", result)

elif choice == "*":
    result = num1 * num2
    print("Result:", result)

elif choice == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error! Division by zero is not allowed.")

else:
    print("Invalid operation selected.")