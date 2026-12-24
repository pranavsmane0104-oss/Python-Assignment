def main():
    no=int(input("enter the number:"))

    if (no%3==0) and (no%5==0):
        print("divisible by 3 and 5:")
    else:
        print("not dividiable by 3 and 5:")


if __name__=="__main__":
    main()
