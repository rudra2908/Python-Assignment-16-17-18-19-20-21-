
def sum_of_factors(num):
    total = 0
    for i in range(1, num + 1):
        if num % i == 0:
            total = total + i
    return total

number = int(input("Enter a number: "))

def main():
    result = sum_of_factors(number)
    print("Sum of factors:", result)

if __name__ == "__main__":
    main()