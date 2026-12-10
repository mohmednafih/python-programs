num=int(input("enter a number:"))
sum=0
temp=num
for i in range(1,num):
    if num%i==0:
        sum+=i
if sum==temp:
    print(num,"is a perfect number")
else:
    print("not a perfect number")


