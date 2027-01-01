import array as arr

# Create an empty integer array
numbers = arr.array('i', [])

n = int(input("Enter number of elements: "))
for i in range(n):
    val = int(input(f"Enter element {i + 1}: "))
    numbers.append(val)

biggest = numbers[0]
for num in numbers:
    if num > biggest:
        biggest = num

print("Largest element:", biggest)
