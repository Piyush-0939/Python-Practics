def main():
    Data = []

    Size = int(input("Enter the no of element: "))
    print("ENter the number: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)
    print("user entered Data is : ",Data)

    Sum = 0
    for x in Data:
        Sum = Sum + x

    print("Summation is : ",Sum)

   
if __name__ =="__main__":
    main()