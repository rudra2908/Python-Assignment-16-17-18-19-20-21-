
def countDig(No):
    count = 0
    while No > 0:
        No = No // 10
        count = count + 1

    return count

def main():
    result =countDig(5187934)
    print("number of digits is : ",result)




if __name__ == "__main__":    
    main()