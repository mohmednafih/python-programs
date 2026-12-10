#upper to lower odd and even count
lower=int(input("enter lower limit:"))
upper=int(input("enter upper limit:"))
even_count=0
odd_count=0
while lower<=upper:
    if lower%2==0:
        even_count+=1
    else:
        odd_count+=1
    lower+=1
print("even count is",even_count)
print("odd count is",odd_count)