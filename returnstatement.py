
# Python Program to Demonstrate Return Statement

print("======================================")
print("       RETURN STATEMENT")
print("======================================")

# 1. Function to add two numbers
def add(a, b):
    return a + b

# 2. Function to subtract two numbers
def subtract(a, b):
    return a - b

# 3. Function to multiply two numbers
def multiply(a, b):
    return a * b

# 4. Function to divide two numbers
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Division by zero is not possible"

# 5. Function to find square
def square(n):
    return n * n

# 6. Function to find factorial
def factorial(n):
    fact = 1

    if n < 0:
        return "Factorial is not defined for negative numbers"

    for i in range(1, n + 1):
        fact = fact * i

    return fact

# 7. Function to check even or odd
def check_even_odd(n):
    if n % 2 == 0:
        return "Even Number"
    else:
        return "Odd Number"

# 8. Function to find largest number
def largest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# Main program
print("\nEnter two numbers:")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

print("\n---------- ARITHMETIC OPERATIONS ----------")
print("Addition:", add(x, y))
print("Subtraction:", subtract(x, y))
print("Multiplication:", multiply(x, y))
print("Division:", divide(x, y))

print("\n---------- OTHER OPERATIONS ----------")
print("Square of first number:", square(x))
print("Factorial of first number:", factorial(x))
print("First number is:", check_even_odd(x))

print("\n---------- LARGEST NUMBER ----------")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

print("Largest number is:", largest(a, b, c))

print("\n======================================")
print("       PROGRAM COMPLETED")
print("======================================")
