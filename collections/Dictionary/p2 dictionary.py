#we want collect a particular value===> we can use Key

dic={'id':101,'fname':'vinay','lname':'k','age':30,'prof':'bigdata'}
print(dic['fname'])
print(dic['age'])
print(dic['prof'])


#we want to print key and value

dic={'id':101,'fname':'vinay','lname':'k','age':30,'prof':'bigdata'}
for i in dic:
        print(i,":",dic[i])

