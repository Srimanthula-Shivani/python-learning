



#usd = int(input("give usd amount:"))
#exchange_rate=0.85
#eur=(0.85*usd)
#
# print(f"Equivalent amount in EUR:{eur}")








#converting temperature
C = int(input("Temperature_celsius:"))
F = (C*(9/5))+32

K = 273.15+C
print(f"Temperature in F:{F}")
print(f"Temperature in K:{K}")













#swapping without using temp

a = int(input("give a value:"))
b = int(input("give b value:"))
a+= b
b = a-b
a = a-b
print(f"value of a is:{a}")
print(f"value of b is:{b}")






#one method using extra variable

a = int(input("enter a value:"))
b = int(input("enter b value:"))##


temp = b
b = a
a = temp
print(f"value of a is : {a}")
print(f"value of b is : {b}")
