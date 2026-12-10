# for i in range(3):
#     for j in range(2):
#         print(i,j)

# i=1
# while False:
#     if i%2==0:
#         break
#     print(i)
#     i+=2

# i=0
# while i<5:
#     print(i)
#     i+=1
#     if i==3:
#         break
# else:
#     print(0)

# x='abcd'
# for i in x:
#     print(i.upper())


#
# print(4+3%5)

# x=1
# while x<=3:
#     print(x *'*',end=' ')
#     x+=1
#
# for i in range(10):
#     if i==5:
#         break
#     print(i)

# x=0
# a=5
# b=5
# if a>0:
#     if b<0:
#         x=x+5
#     elif a>5:
#         x=x+4
#     else:
#         x=x+3
# else:
#     x=x+2
# print(x)

# s='interview'
# print(s[2:8:2])

# x=10
# y=x
# x=20
# print(x,y)

# a=b=c=89

# for i in range(3):
#     pass
# print(i)

# print(10//3)


# num=404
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
#     print("not arms")

# for i in range(5,0):
#     for j in range(1,i-1):
#         print(j,end='')
#     print()


# num=int(input("enter a number:"))
# temp=num
# rev=0
# while temp>0:
#     digit=temp%10
#     rev=rev*10+digit
#     temp//=10
# if rev==num:
#     print("pal")
# else:
#     print("not pl")

# count=0
# for i in range(2,30):
#     flag=0
#     for j in range(2,i):
#         if i%j==0:
#             flag=1
#             break
#     if flag==0:
#         print(i,end=' ')
#         count+=1
#     if count==10:
#         break

# a=0
# b=1
# while a<=100:
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c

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
#     print("armm")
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
#     print('pal')
# else:
#     print("not pl")
#
# count=0
# for i in range(2,30):
#     flag=0
#     for j in range(2,i):
#         if i%j==0:
#             flag=1
#             break
#     if flag==0:
#         print(i,end=' ')
#         count+=1
#     if count==10:
#         break

a=0
b=1
while a<=100:
    print(a)
    c=a+b
    a=b
    b=c
