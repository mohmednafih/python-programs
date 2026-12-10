#age above 22 name,age photne,location

# f=open(r"C:\Users\LENOVO\Downloads\sample4.txt")
# for i in f:
#     data=i.rstrip('\n').split(',')
#     age=data[3]
#     if age>'22':
#        print(data[1:])



#print location chennai fname,lname,age,phone,loc

# f=open(r"C:\Users\LENOVO\Downloads\sample4.txt")
# for i in f:
#     data=i.rstrip('\n').split(',')
#     loc=data[5]
#     if loc=='Chennai':
#        print(data[1:])

#age above 23 and location chennai fname,lname,age

f=open(r"C:\Users\LENOVO\Downloads\sample4.txt")
for i in f:
     data=i.rstrip('\n').split(',')
     age=data[3]
     loc=data[5]
     if age>'23' and loc=='Chennai':
         print(data[1:4])

