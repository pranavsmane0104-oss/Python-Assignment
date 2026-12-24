def table(no):
    table=0

    for i in range(1,11,):
        table=no*i
        print(table)

def main():
    no=int(input("enter the number:"))

    multable=table(no)

    print("multiplication of table:",multable)



if __name__=="__main__":
    main()
