def fibonacci(n):
    # Base cases
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    # Recursive case
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

# Print the first 7 numbers
for i in range(7):
    print(fibonacci(i), end=" ")  # Output: 0 1 1 2 3 5 8
