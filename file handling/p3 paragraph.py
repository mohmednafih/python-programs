#read a paragraph count

f=open('p3 paragraph','r')
dic={}
count=0
for i in f:
    word=i.split()
for j in word:
    if j not in dic:
        dic[j]=1
    else:
        dic[j]+=1
print(dic)
