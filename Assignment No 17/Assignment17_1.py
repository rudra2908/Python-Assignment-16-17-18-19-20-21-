

def add(No1, No2):
    return No1 + No2    

def sub(No1, No2):
    return No1 - No2

def mult(No1, No2):
    return No1 * No2

def div(No1, No2):
    return No1 / No2

def main():
    Value1 = int(input("Enter first number: "))

    Value2 = int(input("Enter second number: "))

    RetAdd = add(Value1, Value2)
    print("Addition is:", RetAdd)

    RetSub = sub(Value1, Value2)
    print("Subtraction is:", RetSub)

    RetMult = mult(Value1, Value2)
    print("Multiplication is:", RetMult)

    RetDiv = div(Value1, Value2)
    print("Division is:", RetDiv)

if __name__ == "__main__":
    main()