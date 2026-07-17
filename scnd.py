numbers = [3, 7, 2, 9, 1]

# Find largest
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

# Remove largest
numbers.remove(largest)

# Find second largest
second_largest = numbers[0]
for num in numbers:
    if num > second_largest:
        second_largest = num


print("Largest:", largest)
print("Second Largest:", second_largest)




