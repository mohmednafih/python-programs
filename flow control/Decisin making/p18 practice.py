#find second largest
#num1=90
#num2=100
#num3=70

#hacker rank

#example of if elif else statement
# num1=int(input("enter first number:"))
# num2=int(input("enter second number:"))
# num3=int(input("enter third number:"))
#
# if (num1>num2 and num1<num3) or (num1>num3 and num1<num2):
#     print(f"the {num1} is second largest")
# elif (num2>num1 and num2<num3) or (num2>num3 and num2<num1):
#     print(f"the {num2} is second largest")
# else:
#     print(f"the {num3} is second largest")

#example of nested if
num1=int(input("enter first number:"))
num2=int(input("enter second number:"))
num3=int(input("enter third number:"))

if num1>num2 and num1>num3:
    if num2>num3:
        print("num2 is second largest")
    else:
        print("num3 is second largest")
elif num2>num1 and num2>num3:
    if num1>num3:
      print("num1 is second largest")
    else:
        print("num3 is second largest")
else:
    if num1>num2:
        print("num1 is second largest")
    else:
        print("num2 is second largest")










