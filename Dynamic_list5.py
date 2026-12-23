def summation(Values):
    Sum = 0
    for X in Values:
        Sum = Sum + X
    return Sum
        
def main():
    Data = []

    size = int(input("Enter the no of element: "))
    print("Enter the number: ")

    for i in range(size):
        No = int(input())
        Data.append(No)
    Answer = summation(Data)

    print("Summation is : ",Answer)
    print("End of applicatin")

if __name__ == "__main__":
    main()