#print even sum and odd sum
lower=int(input("enter lower limit:"))
upper=int(input("enter upper limit:"))
even_sum=0
odd_sum=0
while lower<=upper:
    if lower%2==0:
        even_sum+=lower
    else:
        odd_sum+=lower
    lower+=1
print("odd sum is",even_sum)
print("even sum is",odd_sum)