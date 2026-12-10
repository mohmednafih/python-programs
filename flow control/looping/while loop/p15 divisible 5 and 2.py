#upper to lower divisible by 5 and 2

lower=int(input("enter the lower limit:"))
upper=int(input("enter the upper limit:"))
sum=0
while lower<=upper:
    if lower%5==0 and lower%2==0:
        sum+=lower
    lower+=1
print(sum)

