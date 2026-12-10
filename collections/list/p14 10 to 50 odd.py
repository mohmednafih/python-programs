#10 to 50 print only odd numbers

lst=[]
for i in range(10,51):
    if i%2==1:
        lst.append(i)
print(lst)