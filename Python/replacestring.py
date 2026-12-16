
# Python Program to Replace a String

# Taking input from the user
string = input("Enter a string: ")

# Taking old and new strings
old_string = input("Enter the string to replace: ")
new_string = input("Enter the new string: ")

# Replacing the old string with the new string
result = string.replace(old_string, new_string)

# Displaying the result
print("\nOriginal String:", string)
print("Old String:", old_string)
print("New String:", new_string)
print("After Replacement:", result)
