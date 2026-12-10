num=int(input("enter a number:"))
sum=0
product=1
while num>0:
    digit=num%10
    product=product*digit
    sum=sum+digit
    num=num//10
if product==sum:
    print("spy number")
else:
    print("not a spy number")