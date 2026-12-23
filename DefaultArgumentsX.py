def Area(Radius,PI = 3.14):
    Result = None
    Result = Radius*Radius*PI
    return Result

def main():
    Ans = Area(10.25)
    print(Ans)

    Ans =Area(10.25,7.5)
    print(Ans)

    Ans = Area(PI=7.5, Radius = 10.25)
    print(Ans)

if __name__ == "__main__":
    main()