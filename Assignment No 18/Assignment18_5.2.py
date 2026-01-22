import Assignment18_5

def ListPrime(lst):
    total = 0
    for num in lst:
        if Assignment18_5.ChkPrime(num):
            total = total + num
    return total

n = int(input("Enter number of elements: "))

numbers = []


print("Enter elements:")
for i in range(n):
    numbers.append(int(input()))


result = ListPrime(numbers)
print("Addition of prime numbers is:", result)
