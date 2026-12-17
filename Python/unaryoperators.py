
# Python Program to Demonstrate Unary Operators

# Taking input from the user
a = int(input("Enter a number: "))

# 1. Unary Plus Operator
print("\n--- Unary Plus Operator ---")
print("Original Number:", a)
print("Unary Plus:", +a)

# 2. Unary Minus Operator
print("\n--- Unary Minus Operator ---")
print("Original Number:", a)
print("Unary Minus:", -a)

# 3. Logical NOT Operator
print("\n--- Logical NOT Operator ---")
x = bool(a)
print("Boolean Value:", x)
print("Logical NOT:", not x)

# 4. Bitwise NOT Operator
print("\n--- Bitwise NOT Operator ---")
print("Original Number:", a)
print("Bitwise NOT:", ~a)
