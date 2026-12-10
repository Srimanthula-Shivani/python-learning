


#program2

m1 = int(input("marks in maths:"))
m2 = int(input("marks in science:"))
m3 = int(input("marks in english:"))
sum = (m1+m2+m3)
avg = (sum/3)
per = (sum/300)*100
grade = ""
if per > 90:
    grade = "A"
elif per > 80 and per <=90:
    grade = "B" 
elif per > 70:
    grade = "C"
elif per > 60:
    grade = "D"
elif per > 50:
    grade = "E"
else:
    grade = "p"
    

print(f"Total marks:{sum}")
print(f"Avg:{avg}")
print(f"grade:{grade}")





#program1

str = input("give a str:")
str = str.lower()

a = str.count('a')
e = str.count('e')
i = str.count('i')
o = str.count('o')
u = str.count('u')
print(f"number of vowels:{a+e+i+o+u}")