def addition(NO1,NO2):
    result=NO1+NO2
    return result

def subtraction(NO1,NO2):
    result=NO1-NO2
    return result

def multplication(NO1,NO2):
    result=NO1*NO2
    return result

def Division(NO1,NO2):
    result=NO1/NO2
    return result

def main():
    NO1=int(input("enter first number"))
    NO2=int(input("enter second number"))

    ans=addition(NO1,NO2)
    print("addition:",ans)

    ans=subtraction(NO1,NO2)
    print("subtraction:",ans)

    ans=multplication(NO1,NO2)
    print("multplication:",ans)

    ans=Division(NO1,NO2)
    print("Division:",ans)

if __name__=="__main__":
    main()


