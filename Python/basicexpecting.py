# 1. Input two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# 2. Basic Arithmetic Operations
print("\n--- Arithmetic Operations ---")
print(f"Addition: {num1} + {num2} = {num1 + num2}")
print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
print(f"Multiplication: {num1} * {num2} = {num1 * num2}")

# Handle division by zero safely
if num2 != 0:
    print(f"Division: {num1} / {num2} = {num1 / num2}")
    print(f"Floor Division (quotient): {num1} // {num2} = {num1 // num2}")
    print(f"Modulus (remainder): {num1} % {num2} = {num1 % num2}")
else:
    print("Division, Floor Division, and Modulus: Undefined (cannot divide by zero)")

print(f"Exponentiation (power): {num1} ** {num2} = {num1 ** num2}")

# 3. Comparison Operations
print("\n--- Comparison Operations ---")
print(f"Is {num1} equal to {num2}? : {num1 == num2}")
print(f"Is {num1} greater than {num2}? : {num1 > num2}")
print(f"Is {num1} less than {num2}? : {num1 < num2}")

# 4. Logical Operations
print("\n--- Logical Operations ---")
print(f"Are both numbers positive? : {num1 > 0 and num2 > 0}")
print(f"Is at least one number positive? : {num1 > 0 or num2 > 0}")
