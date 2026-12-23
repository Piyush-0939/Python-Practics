def CheckEven(No):
    return (No % 2 == 0)

def increment(No):
    return No + 1

def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("Input Data: ",Data)

    Fdata = list(filter(CheckEven,Data))
    print("Filter data: ",Fdata)

    Mdata = list(map(increment , Fdata))
    print("Map data: ",Mdata)

if __name__ == "__main__":
    main()