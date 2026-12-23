def Area(Redius,PI):
    Result = 0
    Result = Redius * Redius * PI
    return Result

def main():
    Ans = Area(11.5,3.14)
    print(Ans)

    Ans = Area(Redius = 11.5, PI=3.14)
    print(Ans)

if __name__ == "__main__":
    main()