CheckEven = lambda No : (No % 2 == 0)

def main():
    Data = [1,2,3,4,5,6,7,8,9]
    print("Input data: ",Data)

    Fdata = list(filter(CheckEven , Data))
    print("Filter Data: ",Fdata)

if __name__ == "__main__":
    main()
