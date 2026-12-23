def summation(Values):
    Sum  = 0
    for X in Values:
        Sum = Sum + X
    print("summation is : ",Sum)    
    
def main():
    Data = []

    size = int(input("ENter the no of element: "))
    print("Enter the number: ")

    for i in range(size):
        No = int(input())
        Data.append(No)

    print("User entered data: ",Data)

    summation(Data)

    print("End of application")

if __name__ == "__main__":
    main()