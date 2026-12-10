#1.age above 60-- fname lname age prof
# 2.doctor prof-- fname lname age
#3.age below 50 and prof doctor-- fname lname age
#4. india work-- fname,lname,age,prof
#5. india work and prof doctor-- fname lname age
#6. pilot prof-- fname lname age
#7. each profession count
#8. each location count

#1>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# for i in f:
#      data=i.rstrip('\n').split(',')
#      age=data[3]
#      if age>'60':
#       print(data[1:5])


#2>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# for i in f:
#      data=i.rstrip('\n').split(',')
#      prof=data[4]
#      if prof=='Doctor':
#          print(data[1:4])

#3>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# for i in f:
#      data=i.rstrip('\n').split(',')
#      age=data[3]
#      prof=data[4]
#      if age<'50' and prof=='Doctor':
#          print(data[1:4])

#4>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# for i in f:
#      data=i.rstrip('\n').split(',')
#      loc=data[-1]
#      if loc=='india':
#          print(data[1:4])

#5>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# for i in f:
#      data=i.rstrip('\n').split(',')
#      loc=data[-1]
#      prof=data[4]
#      if loc=='india' and prof=='Doctor':
#          print(data[1:4])


#6>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# for i in f:
#      data=i.rstrip('\n').split(',')
#      prof=data[4]
#      if prof=='Pilot':
#          print(data[1:4])


#6>>>
# f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
# dic={}
# for i in f:
#      data=i.rstrip('\n').split(',')
#      prof=data[4]
#      if prof not in dic:
#          dic[prof]=1
#      else:
#          dic[prof]+=1
# print(dic)


#7>>>
f=open(r"C:\Users\LENOVO\Downloads\customer1.txt")
dic={}
for i in f:
     data=i.rstrip('\n').split(',')
     loc=data[-1]
     if loc not in dic:
         dic[loc]=1
     else:
         dic[loc]+=1
for k,v in dic.items(): #(we can use both methods,but this method is print values like key value pairs
        print(k,":",v)
# print(dic)








