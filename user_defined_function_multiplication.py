def multiplication(NO1,NO2):
    total=0
    total=(NO1*NO2)
    return total


def main():
    NO1=int(input("enter first number"))
    NO2=int(input("enter second number"))

    sum=multiplication(NO1,NO2)

    print("multiplication:",sum)

if __name__=="__main__":
    main()

    
