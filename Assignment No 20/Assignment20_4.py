import threading


def count_small(text):
    count = 0
    for ch in text:
        if ch.islower():
            count += 1

    print("Thread Name:", threading.current_thread().name)
    print("Thread ID:", threading.get_ident())
    print("Lowercase characters:", count)
    print("---------------------------")


def count_capital(text):
    count = 0
    for ch in text:
        if ch.isupper():
            count += 1

    print("Thread Name:", threading.current_thread().name)
    print("Thread ID:", threading.get_ident())
    print("Uppercase characters:", count)
    print("---------------------------")


def count_digits(text):
    count = 0
    for ch in text:
        if ch.isdigit():
            count += 1

    print("Thread Name:", threading.current_thread().name)
    print("Thread ID:", threading.get_ident())
    print("Digits:", count)
    print("---------------------------")

string = input("Enter a string: ")


t1 = threading.Thread(target=count_small, args=(string,), name="Small")
t2 = threading.Thread(target=count_capital, args=(string,), name="Capital")
t3 = threading.Thread(target=count_digits, args=(string,), name="Digits")

t1.start()
t2.start()
t3.start()


t1.join()
t2.join()
t3.join()

print("All threads completed execution")
