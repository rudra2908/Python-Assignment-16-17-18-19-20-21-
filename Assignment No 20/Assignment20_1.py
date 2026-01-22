import threading


def display_even():
    print("Even Thread:")
    for i in range(2, 21, 2):
        print(i)


def display_odd():
    print("Odd Thread:")
    for i in range(1, 20, 2):
        print(i)


even_thread = threading.Thread(target=display_even, name="Even")
odd_thread = threading.Thread(target=display_odd, name="Odd")


even_thread.start()
odd_thread.start()


even_thread.join()
odd_thread.join()

print("Both threads have finished execution")
