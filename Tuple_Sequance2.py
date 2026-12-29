Data = (10,20,30,40)

print(Data)

Data[0] = 11 #'tuple' object does not support item assignment
Data[1] = 21 # 'tuple' object does not support item assignment

Data.append(50)

print(Data)