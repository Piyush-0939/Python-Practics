from functools import reduce

Increment = lambda No : No +1

CheckEven = lambda No: (No % 2 == 0)

Additon = lambda A,B: A + B

def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("Input Data: ",Data)

    Fdata = list(filter(CheckEven,Data))
    print("Filter Data: ",Fdata)

    Mdata = list(map(Increment,Fdata))
    print("Map Data: ",Mdata)

    Rdata = reduce(Additon,Mdata)
    print("Reduce Data: ",Rdata)

if __name__ =="__main__":
    main()