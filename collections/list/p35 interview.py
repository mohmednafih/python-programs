#2.using with this list [10,30,15,4,7,14,20] and make new [90,70,85,96,93,86,80]

lst=[10,30,15,4,7,14,20]
lst1=[]
result=sum(lst)
for i in lst:
    res=result-i
    lst1.append(res)
print(lst1)
