def main():
    Data = []

    Size =int(input("Enter the no of element: "))
    
    print("Please enter the number of times: ",Size)

    for i in range(Size):
        No = int(input(" Enter the number: "))
        Data.append(No)

    print("user entered data: ",Data)
    print(type(Data))

if __name__ == "__main__":
    main()