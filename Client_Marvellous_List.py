import Marvellous_list
def main():
    Data = []

    size = int(input("Enter the no of element: "))
    print("Enter the number: ")

    for i in range(size):
        No = int(input())
        Data.append(No)

    Answer = Marvellous_list.Summation(Data)
    print("Summation is : ",Answer)


if __name__ == "__main__":
    main()