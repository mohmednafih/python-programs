#1 to 25 even numbers square

lst=[i**2 for i in range(1,26) if i%2==0]
print(lst)

#we want elemnts and square
lst=[(i,i**2) for i in range(1,26) if i%2==0]
print(lst)



lst=[(i,i**3)for i in range(1,26)]
print(lst)