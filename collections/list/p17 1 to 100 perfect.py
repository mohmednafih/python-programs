#1 to 100 print only perfect numbers (that is equal to the sum of its proper divisors) (6,28,496,8128)

lst=[]
for i in range(1,101):
    sum=0#
    for j in range(1,i):#(1,27)
        if i%j==0:
            sum+=j
    if sum==i:
        lst.append(i)
print(lst)