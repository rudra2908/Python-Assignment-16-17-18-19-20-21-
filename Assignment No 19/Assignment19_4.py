from functools import reduce

# Accept number of elements
n = int(input("Enter number of elements: "))

numbers = []
print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))


filtered = list(filter(lambda x: x % 2 == 0, numbers))


mapped = list(map(lambda x: x * x, filtered))

result = reduce(lambda a, b: a + b, mapped)

print("Filtered list:", filtered)
print("Mapped list:", mapped)
print("Addition is:", result)
