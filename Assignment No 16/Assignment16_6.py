

def check():
    num = int(input("Enter a number: "))
    if num > 0:
        print("It is a positive number.")
    elif num < 0:
        print("It is a negative number.")
    else:
        print("The number is zero.")

def main():
    check()     

if __name__ == "__main__":
    main()