
def fact():
    num = int(input("Enter a number : "))
    factorial = 1
    for i in range(1, num + 1):
        factorial = factorial * i
    print(f"The factorial is : ", factorial)

def main():
    fact()  

if __name__ == "__main__":  
    main()