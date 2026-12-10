#calculate tax

price=int(input("enter your bike price:"))
if price>100000:
    tax=price*0.15
    print(f"your bike tax is {tax}")
elif 50000<=price<=100000:
    tax=price*0.10
    print(f"your bike tax is {tax}")
else:
    tax=price*0.05
    print(f"your bike tax is {tax}")


#calculation of tax
# tax=(price*15)/100 or price*0.15 or 0.10

#50000<=price<=10000