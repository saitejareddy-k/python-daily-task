
# Python Operators - Complete Program

# Taking input from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# 1. Arithmetic Operators
print("\n--- Arithmetic Operators ---")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b if b != 0 else "Not possible")
print("Floor Division:", a // b if b != 0 else "Not possible")
print("Modulus:", a % b if b != 0 else "Not possible")
print("Exponentiation:", a ** b)

# 2. Relational Operators
print("\n--- Relational Operators ---")
print("Equal:", a == b)
print("Not Equal:", a != b)
print("Greater Than:", a > b)
print("Less Than:", a < b)
print("Greater Than or Equal:", a >= b)
print("Less Than or Equal:", a <= b)

# 3. Assignment Operators
print("\n--- Assignment Operators ---")
x = a
print("Initial value:", x)

x += b
print("After +=:", x)

x -= b
print("After -=:", x)

x *= b
print("After *=:", x)

if b != 0:
    x /= b
    print("After /=:", x)

# 4. Logical Operators
print("\n--- Logical Operators ---")
print("a > 0 and b > 0:", a > 0 and b > 0)
print("a > 0 or b > 0:", a > 0 or b > 0)
print("not (a > b):", not (a > b))

# 5. Bitwise Operators
print("\n--- Bitwise Operators ---")
print("Bitwise AND:", a & b)
print("Bitwise OR:", a | b)
print("Bitwise XOR:", a ^ b)
print("Bitwise NOT of a:", ~a)
print("Left Shift:", a << 1)
print("Right Shift:", a >> 1)

# 6. Membership Operators
print("\n--- Membership Operators ---")
numbers = [10, 20, 30, 40, 50]
print("20 in numbers:", 20 in numbers)
print("60 not in numbers:", 60 not in numbers)

# 7. Identity Operators
print("\n--- Identity Operators ---")
p = [1, 2, 3]
q = p
r = [1, 2, 3]

print("p is q:", p is q)
print("p is r:", p is r)
print("p is not r:", p is not r)
