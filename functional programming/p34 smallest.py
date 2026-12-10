#print second smallest

lst=[76,25,89,10,20,29,85]

unique=list(set(lst))

unique.sort()
print(unique)

second_smallest=unique[1]
print(second_smallest)

lst1=[]
for i in lst:
    if i!=second_smallest:
        lst1.append(i)
print(lst1)

product=1
for i in lst:
    product*=i
print(product)

lst1.sort(reverse=True)
print(lst1)
