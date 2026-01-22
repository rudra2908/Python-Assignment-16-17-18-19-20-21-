import threading


def even_list(numbers):
    even_nums = []
    total = 0

    for num in numbers:
        if num % 2 == 0:
            even_nums.append(num)
            total = total + num

    print("Even elements:", even_nums)
    print("Sum of even elements:", total)


def odd_list(numbers):
    odd_nums = []
    total = 0

    for num in numbers:
        if num % 2 != 0:
            odd_nums.append(num)
            total = total + num

    print("Odd elements:", odd_nums)
    print("Sum of odd elements:", total)


n = int(input("Enter number of elements: "))

values = []
print("Enter elements:")
for i in range(n):
    values.append(int(input()))


t1 = threading.Thread(target=even_list, args=(values,), name="EvenList")
t2 = threading.Thread(target=odd_list, args=(values,), name="OddList")


t1.start()
t2.start()

t1.join()
t2.join()
