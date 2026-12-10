#1 to 30 print divisible by 5 and 2 numbers

lst=[]
for i in range(1,31):
    if i%5==0 and i%2==0:
        lst.append(i)
print(lst)
print(sum(lst))