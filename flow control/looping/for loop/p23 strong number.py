num=int(input("enter a number:"))
sum=0
temp=num
digit=0
while num>0:
    digit=num%10
    num//=10
    fact=1
    i = 1
    while i<=digit:
        fact*=i
        i=i+1
    sum+=fact
if temp==sum:
    print("strong number")
else:
    print("not strong")