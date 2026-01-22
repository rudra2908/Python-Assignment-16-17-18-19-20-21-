def maximum(lst):
    max_num = lst[0]
    for num in lst:
        if num > max_num:
            max_num = num
    return max_num


n = int(input("Enter number of elements: "))

numbers = []


print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))

result = maximum(numbers)
print("Maximum number is:", result)
