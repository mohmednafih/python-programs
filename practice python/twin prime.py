#prime or not
#
# num=int(input("enter a number:"))
# flag=0
# for i in range(2,num):
#     if num%i==0:
#         flag=1
# if flag==1:
#   print("not a prime")
# else:
#     print("prime number")
#
#
#

num=int(input("enter a number:"))
for i in range(2,num):#2 #3 4
   flag=0
   for j in range(2,i):#(2,3)2 (
      if i%j==0:
        flag=1
   if flag==0:
       print(i)


