#calculator method 3

# 1.addition
# 2.substraction
# 3.multiplication
# 4.divison
#
# num1
# num2
#
# choice

def add(num1,num2):
    res=num1+num2
    return res

def subtract(num1,num2):
    res=num1-num2
    return res

def multiplication(num1,num2):
    res=num1*num2
    return res

def division(num1,num2):
    res=num1/num2
    return res

print("1.Addition\n"
        "2.substraction\n"
        "3.multiplication\n"
        "4.division")

num1=int(input("enter number1:"))
num2=int(input("enter number2:"))

choice=int(input("enter your choice:"))

if choice==1:
    print(num1,"+",num2,"=",add(num1,num2))
elif choice==2:
    print(num1,"-",num2,"=",subtract(num1,num2))
elif choice==3:
    print(num1, "*", num2, "=", multiplication(num1, num2))
elif choice==4:
    print(num1, "/", num2, "=", division(num1, num2))
else:
    print("invalid choice")




