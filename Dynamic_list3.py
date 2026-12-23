def summation(Values):
    print("values from summation function are : ",Values)
    
def main():
    Data = []

    Size = int(input("Enter the no of Element: "))

    print("Enter the no: ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    summation(Data)

    print("User entered data: ",Data)

if __name__ == "__main__":
    main()