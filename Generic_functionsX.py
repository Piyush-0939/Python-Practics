def Addition(A,B):
    Result = 0
    Result = A + B
    return Result

def main():
    Ans = Addition(A=10, B=21)
    print(Ans)

    Ans = Addition(A=10.5,B=11.2)
    print(Ans)

    Ans = Addition("Jai", "Ganesh")
    print(Ans)

if __name__ == "__main__":
    main()