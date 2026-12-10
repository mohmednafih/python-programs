num=int(input("enter a number:"))
sum=0
temp=num
count=len(str(num))
while num>0:
    digit=num%10
    product=digit**count
    sum=sum+product
    num=num//10
if sum==temp:
    print("number is armstrong")
else:
    print("not armstrong")
































