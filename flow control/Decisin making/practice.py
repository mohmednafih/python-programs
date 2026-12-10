# num=int(input("enter a number:"))
# if num>0:
#     print("the number is positive")
# elif num<0:
#     print("the number is negative")
# elif num==0:
#     print("the number is zero")
# else:
#     print("invalid number")

# num=int(input("enter a number:"))
# if num%2==0:
#     print("the number is even")
# else:
#     print("the num er is odd")


# num1=int(input("enter a number1:"))
# num2=int(input("enter a number2:"))
# if num1>num2:
#     print("the num1 is largest:")
# else:
#     print("the number2 is largest")

# num1=int(input("enter number1:"))
# num2=int(input("enter number2:"))
# num3=int(input("enter number3:"))
# if num1>num2 and num1>num3:
#     print("num1 large")
# elif num2>num1 and num2>num3:
#     print("num2 is large")
# else:
#     print("num3 is large")


# num=int(input("enter the age:"))
# if num>18:
#     print("eligble vote")
# else:
#     print("not eligible")

# num=int(input("enter a year:"))
# if num%4==0:
#     print("leap year")
# else:
#     print("not leap")

# str=input("enter a str:")
# vowels='aeiou'
# for i in str:
#     if str in vowels:
#         print("vowels")
#     else:
#         print("cons")

# num=int(input("enter a number:"))
# if num%5==0 and num%10==0:
#     print("div")
# else:
#     print("not div")

# i=1
# while i<=3:
#     print(i)
#     i+=1

# for i in range(1,4):
#     for j in range(1,4):
#         print("*",end=' ')
#     print()

# i=5
# while i>2:
#     print(i)
#     i-=


for i in range(3):
    for j in range(3):
        if i==j:
            print("*",end='')
        else:
            print("-",end='')
    print()