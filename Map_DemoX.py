CheckEven = lambda No : (No % 2 == 0)

Increment = lambda No : No + 1

def main():
    Data =[1,2,3,4,5,6,7,8,9]
    print("Input Data: ",Data)

    FData = list(filter(CheckEven, Data))
    print("Filter data: ",FData)

    Mdata = list(map(Increment,FData))
    print("Map Data: ",Mdata)

if __name__ == "__main__":
    main()