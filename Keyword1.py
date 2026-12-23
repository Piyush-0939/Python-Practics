def Display(Age,Name,Marks):
    print("Student Name: ",Name)
    print("Student Age: ",Age)
    print("Student Marks: ",Marks)

def main():
    Display(Age = 34, Name = "Piyush", Marks= 78.90)
    #Display(Age=36,Name= "Piyush",78.90)  # -> this is incomplete and not allowed
    #SyntaxError: positional argument follows keyword argument

if __name__ == "__main__":
    main()