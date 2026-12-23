  #"Write a Python program to check whether a given number is even or odd."
def checkEven(No):
    return (No % 2 == 0)

Result = checkEven(0)
if (Result == True):
    print("No is Even")
else:
    print("No is Odd")