# num=int(input("enter a number:"))
# for i in range(1,num):
#     print(i)


# num=int(input("enter a number:")) add 5 each
# for i in range(num,100,5):
#     print(i)

#reverse
# for i in range(30,0,-5):
#     print(i)

# num=int(input("enter a upper limit:"))
# for i in range(1,num+1):
#     print(i)

# lower=int(input("enter lower:"))
# upper=int(input("enter upper:"))
# for i in range(lower,upper+1):
#     print(i)

# num=int(input("enter a lower number:"))
# num1=int(input("enter a upper number:"))
# sum=0
# for i in range(num,num1+1):
#     sum=sum+i
# print(sum)

# num=int(input("enter a number:"))
# sum=0
# for i in range(1,num+1):
#     sum=sum+i
#     print(sum)


# num=int(input("enter a number:"))
# fact=1
# for i in range(1,num+1):
#     fact=i*fact
#     print(fact)

# num=int(input("enter a number:"))
# fact=1
# for i in range(1,11):
#     res=i*num
#     print(i,"*",num,"=",res)

# lower=int(input("enter a number:"))
# upper=int(input("enter a number:"))
# while lower<=upper:
#     if lower%2==0:
#         print(lower)
#     lower+=1

# lower=int(input("enter a lower:"))
# upper=int(input("enter a upper:"))
# for i in range(lower,upper+1):
#    if  i%2==0:
#     print(i)

# lower=int(input("enter a lower limit:"))
# upper=int(input("enter a upper limit:"))
# for i in range(lower,upper+1):
#     if i%2!=0:
#         print(i)
#

# lower=int(input("enter a lower:"))
# upper=int(input("enter a upper:"))
# for i in range(lower,upper+1):
#     if i%6==2 and i%2==0:
#         print(i)

# lower=int(input("enter a lower:"))
# upper=int(input("enter a upper:"))
# sum=0
# for i in range(lower,upper+1):
#     if i%2==0:
#        sum+=1
# print(sum)


# lower=int(input("enter a number;"))
# upper=int(input("enter a number:"))
# even_sum=0
# odd_sum=0
# for i in range(lower,upper+1):
#     if i%2==0:
#         even_sum+=i
#     else:
#         odd_sum+=i
# print("even sum is",even_sum)
# print("odd sum is",odd_sum)

# lower=int(input("enter a lower limit:"))
# upper=int(input("enter a upper limit:"))
# flag=0
# for i in range(lower,upper+1):
#     if lower%i==0:
#         flag=1
# if flag>1:
#     print("prime number")
# else:
#     print("not prime")


# year=int(input("enter a year:"))
# if year%400==0 or (year%4==0 and year%100!=0):
#     print("leap year")
# else:
#     print("not leap")
#

# num=int(input("enter a number:"))
# length=len(str(num))
# sum=0
# temp=num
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
# flag=0
# for i in range(2,num):
#     if num%i==0:
#         flag=1
# if flag>1:
#     print("not prime")
# else:
#     print("prime")

# num=int(input("enter a number:"))
# sum=0
# temp=num
# for i in range(1,num):
#     if num%i==0:
#         sum+=i
# if sum==num:
#     print("perfect")
# else:
#     print("not")

# num=int(input("enter a number:"))
# a=0
# b=1
# for i in range(0,num):
#     print(a)
#     c=a+b
#     a=b
#     b=c

# for i in range(1,7):
#     for j in range(1,i+1):
#         print(i*j,end=' ')
#     print()

# for i in range(1,6):
#     for j in range(1,i+1):
#         print(j,end=' ')
#     print()

# for i in range(1,6):
#     for j in range(i,0,-1):
#         print(j,end=' ')
#     print()

for i in range(5,0,-1):
    for j in range(6-i):
        print(" ",end=' ')
    for k in range(1,i+1):
        print("*",end=' ')
    print()