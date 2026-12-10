# WHILE LOOP PRACTICE QUESTIONS
# 1-BUS TICKET BOOKING SYSTEM
#
# seats=10
# while seats>0:
#     print("one seat booked")
#     seats=seats-1
#     print(f"remaining seats:{seats}")
# print("bus is full")

#2-MOBILE BALANCE SYSTEM

# balance=500
# while balance>0:
#     amount=int(input("enter the amount you spent:"))
#     balance=balance-amount
#     print(f"the remaining balance is {balance}")
# print("balance is exhausted")

#3-ONLINE EXAM ATTENDANCE

# name=""
# while name!="done":
#     name=input("enter student name:")
#     print("attendance recording completed")


#4-WATER TANK FILLING SYSTEM

# water=0
# while water<1000:
#     water=water+100
#     print("current water level",water)
# print("tank is full")

#5-SHOPPING CART SYSTEM
# total=0
# price=1
# while price!=0:
#     price=int(input("enter the price:"))
#     total=total+price
# print("total cost:",total)

num=int(input("enter a number:"))
sum=0
while num!=0:
     digit=num%10
     if digit%2==0:
         sum+=digit
     num=num//10
print(num)