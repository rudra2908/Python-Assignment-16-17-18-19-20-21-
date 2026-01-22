from functools import reduce


n = int(input("Enter number of elements: "))

numbers = []
print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))


filtered = list(filter(lambda x: x >= 70 and x <= 90, numbers))


mapped = list(map(lambda x: x + 10, filtered))


product = reduce(lambda a, b: a * b, mapped)

print("Filtered list:", filtered)
print("Mapped list:", mapped)
print("Product is:", product)
