#sentence count

sen='apple banana apple grapes banana'
dic={}
word=sen.split()
print(word)
for i in word:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
print(dic)
