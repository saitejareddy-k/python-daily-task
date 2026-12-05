
# Python Program to Print Triangle Patterns

print("PYTHON TRIANGLE PATTERN PROGRAM")
print("--------------------------------")

n = int(input("Enter number of rows: "))

print("\n1. Right Angle Triangle")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

print("\n2. Inverted Right Angle Triangle")

for i in range(n, 0, -1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()

print("\n3. Pyramid Triangle")

for i in range(1, n + 1):
    for j in range(n - i):
        print(" ", end=" ")
    for k in range(2 * i - 1):
        print("*", end=" ")
    print()

print("\n4. Number Triangle")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

print("\n5. Same Number Triangle")

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(i, end=" ")
    print()

print("\nProgram Completed Successfully!")
