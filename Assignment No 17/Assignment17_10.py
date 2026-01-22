def SumDigit(No):
    sum = 0 
    while(No > 0):
        digit = No % 10
        sum = sum + digit
        No = No // 10
    return sum

def main():
    result = SumDigit(5187934)
    print("Sum of digits is : ",result)

if __name__ == "__main__":
    main()    