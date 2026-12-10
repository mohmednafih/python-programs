# unit=int(input("enter unit amount:"))
# if unit<100:
#     amount=(unit*3)
# elif (100<=unit<=200):
#     amount=(unit*5)
# else:
#     amount=(unit*8)
# print(f"the amount of unit is {amount} ")

# age=int(input("enter your age:"))
# if age<12:
#     ticket=100
# elif 12<=age<=60:
#     ticket=200
# else:
#     ticket=150
# print(f"your ticket amount is {ticket}")

# income=int(input("enter your annual income:"))
# if income>1000000:
#     tax=(income*30)/100
# elif 500000<=income<=1000000:
#     tax=(income*20)/100
# else:
#     tax=(income*10)/100
# print(f"your tax amount is {tax}")


# x=0
# for i in range(5):
#     x+=i
# print(x)

# num=int(input("enter a number:"))
# length=len(str(num))
# temp=num
# sum=0
# while temp>0:
#     digit=temp%10
#     tot=digit**length
#     sum+=tot
#     temp//=10
# if sum==num:
#     print("armstrong")
# else:
#     print("not")

# num=int(input("enter a number:"))
# temp=num
# rev=0
# while temp>0:
#     digit=temp%10
#     rev=rev*10+digit
#     temp//=10
# if rev==num:
#     print("palindrome")
# else:
#     print("no")


# b=1
# while a<=100:
#     print(a,end=' ')
#     c=a+b
#     a=b
#     b=c

# count=0
# for i in range(2,30):
#     flag=0
#     for j in range(2,i):
#         if i%j==0:
#             flag=1
#             break
#     if flag==0:
#         print(i,end=" ")
#         count+=1
#     if count==10:
#         break


# cart=5500
# if cart<2000:
#     amount=cart
# elif 2000<=cart<=5000:
#     amount=cart-(cart*10/100)
# else:
#     amount=cart-(cart*25/100)
# print(f"final amount is",{amount})

for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=' ')
    print()









