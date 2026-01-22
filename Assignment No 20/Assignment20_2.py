import threading


def even_factors(num):
    total = 0
    print("Even factors:")
    for i in range(1, num + 1):
        if num % i == 0 and i % 2 == 0:
            print(i)
            total = total + i
    print("Sum of even factors:", total)

def odd_factors(num):
    total = 0
    print("Odd factors:")
    for i in range(1, num + 1):
        if num % i == 0 and i % 2 != 0:
            print(i)
            total = total + i
    print("Sum of odd factors:", total)


number = int(input("Enter a number: "))


t1 = threading.Thread(target=even_factors, args=(number,), name="EvenFactor")
t2 = threading.Thread(target=odd_factors, args=(number,), name="OddFactor")


t1.start()
t2.start()


t1.join()
t2.join()

print("Exit from main")
