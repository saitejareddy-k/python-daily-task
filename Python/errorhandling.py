
# Python Program for Error Handling

try:
    # Taking input from user
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    # Performing division
    result = a / b

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")

except ValueError:
    print("Error: Please enter valid numbers!")

else:
    print("Division Result:", result)

finally:
    print("Program execution completed.")
