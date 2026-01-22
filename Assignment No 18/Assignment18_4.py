def frequency(lst, value):
    count = 0
    for num in lst:
        if num == value:
            count = count + 1
    return count


n = int(input("Enter number of elements: "))

numbers = []


print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))

search = int(input("Enter number to find frequency: "))

result = frequency(numbers, search)
print("Frequency is:", result)
