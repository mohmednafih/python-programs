#student
#
# class Student:
#     def setvalue(self,id,fname,lname,cource,semester,collname):
#         self.id=id
#         self.fname=fname
#         self.lname=lname
#         self.cource=cource
#         self.semester=semester
#         self.collname=collname
#
#     def printvalue(self):
#         print(self.id,self.fname,self.lname,self.cource,self.semester,self.collname)
#
# student1=Student()
# student1.setvalue(101,'nafih','t','bca',6 ,'mes kalladi college')
# student1.printvalue()
#
# student2=Student()
# student2.setvalue(102,'safvan','k','bba',5,'najath college')
# student2.printvalue()
#
# student3=Student()
# student3.setvalue(103,'shiyas','m','bcom',3,'gems college')
# student3.printvalue()
#
# student4=Student()
# student4.setvalue(104,'rinshad','p','history',4,'iss colllege')
# student4.printvalue()
#
# student5=Student()
# student5.setvalue(105,'sherbeen','v','physics',6,'mstm college')
# student5.printvalue()
#


#the college name was same for everyone,do we didn't pass college name into all values
#a value is same for everyone here,(college name) so this is a static value
#Static value
#static variable class nte ullil aan define cheyyunnath so didn't pass a collname in set value only pass in printvalue


class Student:
    collname='MES'
    def setvalue(self,id,fname,lname,cource,semester):
        self.id=id
        self.fname=fname
        self.lname=lname
        self.cource=cource
        self.semester=semester


    def printvalue(self):
        print(self.id,self.fname,self.lname,self.cource,self.semester,Student.collname)

student1=Student()
student1.setvalue(101,'nafih','t','bca',6 )
student1.printvalue()

student2=Student()
student2.setvalue(102,'safvan','k','bba',5)
student2.printvalue()

student3=Student()
student3.setvalue(103,'shiyas','m','bcom',3)
student3.printvalue()

student4=Student()
student4.setvalue(104,'rinshad','p','history',4)
student4.printvalue()

student5=Student()
student5.setvalue(105,'sherbeen','v','physics',6)
student5.printvalue()









