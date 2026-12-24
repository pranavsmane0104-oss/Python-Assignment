def checkgreater(no1,no2):
    if (no1>no2):
        return no1
    else:
        return no2


def main():
    no1=int(input("enter no1:"))
    no2=int(input("enter no2:"))

    ans=checkgreater(no1,no2)

    print("checkgreater number is:",ans)





if __name__=="__main__":
    main()
