def minimum(lst):
    min_num = lst[0]
    for num in lst:
        if num < min_num:
            min_num = num
    return min_num


n = int(input("Enter number of elements: "))

numbers = []


print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))

result = minimum(numbers)
print("Minimum number is:", result)
