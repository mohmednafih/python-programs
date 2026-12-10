# list 5 to 150 range
# print only prime numbers list append

lst=[]
for i in range(5,150):
    flag=0
    for j in range(2,i):
        if i%j==0:
            flag=1
            break
    if flag==0:
        lst.append(i)
print(lst)


    
