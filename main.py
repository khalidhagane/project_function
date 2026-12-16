
# Create functions

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b


# Get user input

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

operator = input("Enter the operator (+, -, *, /): ")


# Perform calculation

if operator == "+":
    result = add(num1, num2)

elif operator == "-":
    result = subtract(num1, num2)

elif operator == "*":
    result = multiply(num1, num2)

elif operator == "/":
    result = divide(num1, num2)

else:
    result = "Invalid operator"


# Display result

print("The result is:", result)
