#Element found using binary search

lst=[10,25,35,1,7,9,56,13,48,12,11]
lst.sort()
print(lst)
low=0
upper=len(lst)-1
search=int(input("enter your search element:")) #13
flag=0
while low<=upper: #0<=10
    mid=(low+upper)//2 #(0+10)//2=5  (6+10)//2=8
    if search>lst[mid]: #13>9   13>13
        low=mid+1  #low=5+1
    elif search<lst[mid]:  #13<13
        upper=mid-1
    elif search==lst[mid]:  #13==13
        flag=1
        break
if flag>0:
    print("element found")
else:
    print("element not found")



