#Dictionary (this is a key value pair)
#eg;
# id:101       key=id  value=101
# fname:nafi


#1- how to define
dic={}

dic1={'id':101,'fname':'nafih','lname':'thekkan','age':21,'prof':'data science'}
print(dic1)

#2-it supported heterogenous data

#3-insertion order is preserved


#4-it didn't support duplicate keys

dic1={'id':101,'fname':'nafih','lname':'thekkan','age':21,'age':22}
print(dic1)

#but it support duplicate values
dic1={'id':101,'fname':'nafih','lname':'thekkan','age':30,'marks':30}
print(dic1)

#5-Dictionary is Mutable



sen='apple banana apple grapes banana'
dic={}
word=sen.split()
print(word)















