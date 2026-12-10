# input statements:
a = int(input("give a value :"))
print(a)









#example 11
x,y = input("enter name and age:").split(",")
print(f"name:{x},age:{y} years")











#example 10


x,y = input("enter a,b values:").split(",")
a = int(x)
b = int(y)
print("10>5:",10>5,",10<5:",10<5,",10==5:",10==5,",10!=5:",10!=5,sep="")











#example 9

x,y = input("enter a and b values:").split(",")
a = int(x)
b = int(y)

print("Addition:",a+b,",Subtraction:",a-b,",Multipication:",a*b,",Division:",a/b,sep="")






#example 8

a = int(input("enter a value:"))
b = int(input("enter b value:"))
print("Addition :",a+b , ",subtraction :",a-b, ",multiplication :",a*b, ",division :",a/b)






#example 7

n = int(input("enter n:"))
print("countdown: 5 4 3 2 1 ",end = "Blast off")






#example 6

inp = input("enter name and age:")
name,age = inp.split(",")


print("name:",name,",age:",age,sep="")







#example 5

a = input()
x,y,z = a.split(" ")
sum = int(x)+int(y)+int(z)
print(sum)




#example 4

num = float(input("Enter a number :"))
print("Value of Pi:",num,sep="")







#example 3

num = int(input("enter a number :"))
print("You entered :",num,sep="" )








#example 2

name = input("enter a name :")
print("Hello",name,sep="," ,end="!")







#example1
name = input("enter your name :")
age = int(input("enter your age :"))
print("hello," + name + "! you are",age, "years old")

#exapmle 
a = int(input("give a value :"))
b = int(input("give b value :"))
print(a,b,a,b,sep=",",end=" ended here")