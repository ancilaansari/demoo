n = int(input("Enter number of elements: "))

y = []

for i in range(n):
    y.append(int(input("Enter number: ")))

# Bubble Sort
for i in range(n):
    for j in range(0, n - i - 1):
        if y[j] > y[j + 1]:
            y[j], y[j + 1] = y[j + 1], y[j]



print('Sorted list:', y)
print('Largest element is', y[-1])
print('Second largest element is', y[-2])