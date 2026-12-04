# Using sorted() - keeps the original list unchanged
numbers = [42, 12, 89, 5, 27]
ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)

print("Ascending:", ascending)    # [5, 12, 27, 42, 89]
print("Descending:", descending)  # [89, 42, 27, 12, 5]

# Using .sort() - modifies the list in place
fruits = ["banana", "apple", "cherry"]
fruits.sort()
print("Alphabetical:", fruits)    # ['apple', 'banana', 'cherry']
