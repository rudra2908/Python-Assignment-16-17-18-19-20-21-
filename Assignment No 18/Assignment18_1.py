def add_elements(lst):
    total = 0
    for num in lst:
        total = total + num
    return total


n = int(input("Enter number of elements: "))

numbers = []


print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))

result = add_elements(numbers)
print("Output:", result)
