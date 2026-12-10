#divisible by 5 and 2
lower=int(input("enter lower limit:"))
upper=int(input("enter upper limit:"))
for i in range(lower,upper+1):
    if i%5==0 and i%2==0:
        print(i)

