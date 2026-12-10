num=int(input("enter a number:"))
sum=0
temp=num
while num>0:
    digit=num%10
    sum=sum+digit
    num=num//10
num=temp
if num%sum==0:
   print(f"so,{num} is a harshad number")
else:
   print("not a harshad number")
