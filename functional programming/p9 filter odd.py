#print odd numbers and their sum

lst=[1,2,3,4,5,6,7,8,9,10]
f=list(filter(lambda num:num%2==1,lst))
f1=list(map(lambda num:num**2,f))
print(f)
print(f1)