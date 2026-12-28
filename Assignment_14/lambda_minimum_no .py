max=lambda no1,no2:no1<no2

def main():
    No1=int(input("Enter the first no:"))
    No2=int(input("Enter The Second no:"))

    maxno=max(No1,No2)

    if (maxno==True):
        print("First No Is minimum")
    else:
        print("Second No Is minimum")

if __name__=="__main__":
    main()