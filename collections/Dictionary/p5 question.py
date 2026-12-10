#add id fname lname age prof loc
#add salary in to the dic
#update the last name
#remove loc
#print the key:value(downwards
#clear all the dic


dic={'id':101,'fname':'nafih','lname':'thekkan','age':21,'prof':'data','loc':'palakkad'}
print(dic)
dic['salary']=1000
print(dic)
dic['lname']='t'
print(dic)
dic.pop('loc')
print(dic)
for i in dic:
    print(i,":",dic[i])
dic.clear()
print(dic)