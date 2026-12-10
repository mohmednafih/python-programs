#print longest string

lst=['apple','orange','mango','grape']
longest=lst[0]
for i in lst:
    if len(i)>len(longest):
        longest=i
print(longest)
