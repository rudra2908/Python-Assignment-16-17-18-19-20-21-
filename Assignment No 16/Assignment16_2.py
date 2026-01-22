def ChkNum():
    num=int(input("Enter a number: "))
    if(num%2==0):
        print("Even number")  
    else:
        print("Odd number")

def main():
    ChkNum()

if __name__=="__main__":
    main()