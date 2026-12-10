#element found using linear search
#not found
#linear search algorithm

lst=[10,5,3,7,15,20,25,40,21,6,1,4]
num=int(input("enter a number:"))
flag=0
for i in lst:
    if i==num:
        flag=1
        break
if flag>0:
    print("Element Found")
else:
    print("Not Found")
