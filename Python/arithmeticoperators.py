
# Python Program to Demonstrate Arithmetic Operators

print("================================")
print("     ARITHMETIC OPERATORS")
print("================================")

# Read two numbers from the user
num1 = int(input("Enter First Number: "))
num2 = int(input("Enter Second Number: "))

# Perform Arithmetic Operations

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

# Check division by zero
if num2 != 0:
    division = num1 / num2
    modulus = num1 % num2
    floor_division = num1 // num2
else:
    division = "Not Possible"
    modulus = "Not Possible"
    floor_division = "Not Possible"

exponentiation = num1 ** num2

# Display Results
print("\n========== RESULTS ==========")

print("First Number       :", num1)
print("Second Number      :", num2)

print("Addition (+)       :", addition)
print("Subtraction (-)    :", subtraction)
print("Multiplication (*) :", multiplication)
print("Division (/)       :", division)
print("Modulus (%)        :", modulus)
print("Floor Division (//):", floor_division)
print("Exponentiation (**) :", exponentiation)

print("=============================")
print("Program Executed Successfully!")
print("=============================")
