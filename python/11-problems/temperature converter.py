a = int(input("enter temperature:"))
units = input("enter units:")

C = (a-32)*5/9
F = (C*(9/5))+32
K = (273.15+C)
if units == C:
    print(f"temperature in F: {F}")
    print(f"temperature in K: {K}")
elif units == F:
    print(f"temperature in C : {C}")
    print(f"temperature in K : {K}")
else:
    print(f"temprrature in C:{C}")
    print(f"temperature in F :{F}")