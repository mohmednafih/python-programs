#2. least number of times

string='mississippi'
dic={}
for j in string:
    if j not in dic:
        dic[j]=1
    else:
        dic[j]+=1

min_key=min(dic,key=dic.get)
print("key:",min_key)
print("values:",dic[min_key])