def add(num1,num2):
    res=(num1+num2)
    return res
def sub(num1,num2):
    res=(num1-num2)
    return res
def mul(num1,num2):
    res=(num1*num2)
    return res
def div(num1,num2):
    res=(num1/num2)
    return res

print("1.Addition\n"
      "2.Substract\n"
      "3.Multiplication\n"
      "4.Division")

num1=int(input("enter first number:"))
num2=int(input("enter second number:"))

choice=int(input("enter your choice:"))

if choice==1:
    print(num1, "+", num2, "=", add(num1, num2))
elif choice==2:
    print(num1, "-", num2, "=", sub(num1, num2))
elif choice==3:
    print(num1, "*", num2, "=", mul(num1, num2))
elif choice==4:
    print(num1, "/", num2, "=", div(num1, num2))
else:
    print("invalid choice")




