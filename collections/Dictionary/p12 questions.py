#3.longest occurring the word in the list

lst=['apple','orange','apple','grapes','apple','banana']
dic={}
long=0
max=''
for i in lst:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
        if dic[i]>long:
            long=dic[i]
            max=i
print(max,"=",long)