#electricity bill

unit=int(input("enter unit:"))
if unit<=100:
  amount=0
elif 101<=unit<=200:
    amount=(unit-100)*5
else:
    amount=(unit-200)*10+500
print("your payment is",amount)


