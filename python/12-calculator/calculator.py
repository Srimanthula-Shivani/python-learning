





num1 = int(input("give 1st number:"))
num2 = int(input("give 2nd number:"))
operator = input()

if operator == "+":
 print(f"Addition of 2 numbers is {num1+num2}")
elif operator == "-":
    print(f"Subtration of 2 numbers is {num1-num2}")
elif operator == "*":
    print(f"Multiplication of 2 numbers is {num1*num2}")
elif operator == "/":
    print(f"Division of 2 numbers is {num1/num2}")
else:
    print("not valid")

