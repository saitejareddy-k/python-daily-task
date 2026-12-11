
# Python Program to Demonstrate Looping Statements

print("======================================")
print("       LOOPING STATEMENTS")
print("======================================")

# 1. FOR LOOP
print("\n1. FOR LOOP")
print("--------------------------------------")

print("Numbers from 1 to 10:")

for i in range(1, 11):
    print(i, end=" ")

# Sum using for loop
total = 0

for i in range(1, 11):
    total = total + i

print("\nSum of first 10 numbers:", total)


# 2. WHILE LOOP
print("\n\n2. WHILE LOOP")
print("--------------------------------------")

i = 1

print("Numbers from 1 to 10:")

while i <= 10:
    print(i, end=" ")
    i = i + 1


# Sum using while loop
i = 1
total = 0

while i <= 10:
    total = total + i
    i = i + 1

print("\nSum of first 10 numbers:", total)


# 3. NESTED FOR LOOP
print("\n\n3. NESTED FOR LOOP")
print("--------------------------------------")

for i in range(1, 6):
    for j in range(1, 6):
        print("*", end=" ")
    print()


# 4. BREAK STATEMENT
print("\n4. BREAK STATEMENT")
print("--------------------------------------")

for i in range(1, 11):
    if i == 6:
        break
    print(i, end=" ")

print("\nLoop stopped at 6")


# 5. CONTINUE STATEMENT
print("\n\n5. CONTINUE STATEMENT")
print("--------------------------------------")

for i in range(1, 11):
    if i == 5:
        continue
    print(i, end=" ")

print("\nNumber 5 is skipped")


# 6. PASS STATEMENT
print("\n\n6. PASS STATEMENT")
print("--------------------------------------")

for i in range(1, 6):
    if i == 3:
        pass
    print(i, end=" ")

print("\nPass statement executed")


# 7. MULTIPLICATION TABLE
print("\n\n7. MULTIPLICATION TABLE")
print("--------------------------------------")

num = int(input("Enter a number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)


# 8. FACTORIAL USING FOR LOOP
print("\n8. FACTORIAL")
print("--------------------------------------")

n = int(input("Enter a number for factorial: "))

fact = 1

if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial of", n, "is:", fact)


# END OF PROGRAM
print("\n======================================")
print("       PROGRAM COMPLETED")
print("======================================")
