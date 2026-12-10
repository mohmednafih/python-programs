#add values

class Person:
    def setvalue(self,id,fname,lname,age,prof,salary):
        self.id=id
        self.fname=fname
        self.lname=lname
        self.age=age
        self.prof=prof
        self.salary=salary

    def printvalue(self):
        print(self.id,self.fname,self.lname,self.age,self.prof,self.salary)

person1=Person()
person1.setvalue(101,'nafi','thekkan',21,'data',12000)
person1.printvalue()