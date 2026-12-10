#sum of even numbers
l=int(input("enter lower number:"))
u=int(input("enter upper number:"))
sum=0
while l<=u:
    if l%2==0:
      sum+=l
    l+=1
print(sum)
