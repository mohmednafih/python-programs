#1-Smart Traffic Fine System

speed=int(input("enter your vehicle sped:"))
if speed>120:
    print("License Suspended Recommended")
elif 101<=speed<=120:
    print("Fine $2000")
elif 81<=speed<=100:
    print("Fine $500")
elif 61<=speed<=80:
    print("Warning")
else:
    print("Safe Driving")

# 2-ATM Cash Withdraw System
withdraw=int(input("enter your withdraw amount:"))
balance=float(input("enter your balance:"))
if withdraw<=0:
    print("invalid amount")
elif balance==0:
    print("account empty")
elif withdraw>balance:
    print("insufficient balance")
elif withdraw==balance:
    print("account will become empty")
else:
    print("transaction successful")

# 3-hospital emergency priority system
temp=float(input("enter your temperature:"))
if temp<=0:
    print("no treatment required")
elif 1<=temp<=3:
    print("normal checkup")
elif 4<=temp<=6:
    print("priority consultation")
elif 7<=temp<=8:
    print("emergency ward")
else:
    print("icu admission")

# 4-online exam result system
score=int(input("enter your score:"))
if score>=100:
    print("perfect score")
elif 75<=score<=99:
    print("passed with distinction")
elif 50<=score<=74:
    print("passed")
elif 35<=score<=49:
    print("re-appear")
else:
    print("failed")

# 5-parking fee system
hours=int(input("enter total hour:"))
if hours<=0:
    print("invalid entry")
elif 1<=hours<=2:
    print("$20")
elif 3<=hours<=5:
    print("$50")
elif 6<=hours<=10:
    print("$100")
else:
    print("$200")

# 6-mobile data usage alert
data=float(input("enter total data used:"))
if data<0:
    print("no usage")
elif 1<=data<=2:
    print("normal usage")
elif 3<=data<=5:
    print("high usage")
elif 6<=data<=8:
    print("warning")
else:
    print("limit exceeded")

# 7-water reservoir monitoring system
water=int(input("enter water percentage:"))
if water==0:
    print("reservoir empty")
elif 1<=water<=25:
    print("critical level")
elif 26<=water<=50:
    print("low level")
elif 51<=water<=75:
    print("normal level")
elif 76<=water<=100:
    print("full capacity")
else:
    print("flood alert")

#8-airport baggage check system
luggage=int(input("enter luggage kg:"))
if luggage==0:
    print("no luggage")
elif 1<=luggage<=15:
    print("allowed")
elif 16<=luggage<=25:
    print("extra charge")
elif 26<=luggage<=40:
    print("heavy baggage")
else:
    print("not allowed")













