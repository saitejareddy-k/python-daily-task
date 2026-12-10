
# Python Program to Compare Two Strings

print("===================================")
print("       STRING COMPARISON")
print("===================================")

# Read two strings from the user
str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

# Display the entered strings
print("\nFirst String  :", str1)
print("Second String :", str2)

print("\n---------- STRING COMPARISON ----------")

# 1. Equal to comparison
if str1 == str2:
    print("Both strings are equal.")
else:
    print("Both strings are not equal.")

# 2. Not equal comparison
if str1 != str2:
    print("Both strings are different.")
else:
    print("Both strings are the same.")

# 3. Greater than comparison
if str1 > str2:
    print("First string is greater than second string.")
else:
    print("First string is not greater than second string.")

# 4. Less than comparison
if str1 < str2:
    print("First string is smaller than second string.")
else:
    print("First string is not smaller than second string.")

# 5. Greater than or equal comparison
if str1 >= str2:
    print("First string is greater than or equal to second string.")
else:
    print("First string is not greater than or equal to second string.")

# 6. Less than or equal comparison
if str1 <= str2:
    print("First string is less than or equal to second string.")
else:
    print("First string is not less than or equal to second string.")

# 7. Case-insensitive comparison
if str1.lower() == str2.lower():
    print("Both strings are equal ignoring case.")
else:
    print("Both strings are different ignoring case.")

# 8. Compare string lengths
if len(str1) == len(str2):
    print("Both strings have the same length.")
elif len(str1) > len(str2):
    print("First string has more characters.")
else:
    print("Second string has more characters.")

# 9. Check whether strings are identical
if str1 is str2:
    print("Both strings refer to the same object.")
else:
    print("Both strings may refer to different objects.")

print("\n---------- PROGRAM COMPLETED ----------")
