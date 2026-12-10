# print only odd numbers
lower=int(input("enter lower number:"))
upper=int(input("enter upper number:"))
while lower<=upper:
    if lower%2!=0:
        print(lower)
    lower+=1