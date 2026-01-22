from functools import reduce

# Function to check prime number
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True

# Accept number of elements
n = int(input("Enter number of elements: "))

numbers = []
print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))


filtered = list(filter(is_prime, numbers))


mapped = list(map(lambda x: x * 2, filtered))

maximum = reduce(lambda a, b: a if a > b else b, mapped)

print("Filtered (Prime numbers):", filtered)
print("Mapped (After multiplying by 2):", mapped)
print("Maximum number is:", maximum)
