##create a file and add some numbers into the file read the file using python and add the numbers into a list
# and print the list
# also find the sum of the list

#
# f=open('p2 numbers','r')
# lst=[]
# for i in f:
#     lst.append(i)
# print(lst)   #ingane cheyyumbol \n verum,so another method below


f=open('p2 numbers','r')
lst=[]
for i in f:
    lst.append(int(i.rstrip('\n')))
print(lst)
print(sum(lst))
