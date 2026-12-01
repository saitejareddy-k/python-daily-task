
# Python Program to Check Division

print("====================================")
print("       DIVISION CALCULATOR")
print("====================================")

# Function to perform division
def check_division():

    try:
        # Taking input from user
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))

        print("\n---------- DIVISION PROCESS ----------")

        # Checking divisor
        if num2 == 0:
            print("Error: Division by zero is not possible!")

        else:
            # Performing division
            result = num1 / num2

            print("First Number  :", num1)
            print("Second Number :", num2)
            print("Division Result:", result)

            print("\nDivision performed successfully!")

    # Handling invalid input
    except ValueError:
        print("Error: Please enter valid numeric values!")

    # Handling division error
    except ZeroDivisionError:
        print("Error: Cannot divide a number by zero!")

    # Finally block
    finally:
        print("\nThank you for using the calculator!")
        print("====================================")


# Main program
check_division()
