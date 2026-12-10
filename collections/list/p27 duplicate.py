#print no duplicate vales in new list

lst=[10,15,20,40,10,15,20,40,10,15,40,60]
lst1=[]
for i in lst:
    if i not in lst1:
        lst1.append(i)
print(lst1)