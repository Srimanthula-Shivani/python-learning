a= int(input("enter a year:"))
if a%4 == 0:
    print("it is a leap year")
elif (a%100 and a%400) == 0:
    print("it is is a leap year")
elif (a%100 == 0 and a%400 !=0):
    print("it is not a leap year")
else:
    print("not a leap year")