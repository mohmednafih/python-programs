#print shortest string

lst=['python','ai','EDA','machinelearning','deeplearning''mysql']
shortest=lst[0]
for i in lst:
    if len(i)<len(shortest):
        shortest=i
print(shortest)

