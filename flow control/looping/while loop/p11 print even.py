#lower to upper print only even numbers

lower=int(input("enter a number:"))
upper=int(input("enter a number:"))
while lower<=upper:
    if lower%2==0:
        print(lower)
    lower+=1
