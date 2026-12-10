#4.check for duplicates characters

string='unique'
dic={}
flag=0
for i in string:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
        if dic[i]>1:
            flag=1
if flag>0:
    print("yes")
else:
    print("no")
