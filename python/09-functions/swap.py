
def swap(a,b):
    a+= b
    b = a-b
    a = a-b
    print(f"value of a is:{a}")
    print(f"value of b is:{b}")
swap(5,1)
swap(2,3)
swap(1,3)
