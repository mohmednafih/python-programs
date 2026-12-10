#print 1 to 100 elements
#print only even numbers in range
#print only odd numbers in range
#print sum of elements and even and odd numbers

lst=[]
even=[]
odd=[]
for i in range(1,101):
    lst.append(i)
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(lst)
print(even)
print(odd)
print(sum(lst))
print(sum(even))
print(sum(odd))