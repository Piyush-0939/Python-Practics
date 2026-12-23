def checkEven(No):
    if(No % 2 == 0):
        return True
    else:
        return False

Answer = checkEven(12)
if(Answer == True):
    print("The number is Even")
else:
    print("The number is Odd")

print("End of Application")