#class employee
#id fname lname age dept salary company name
#same dept
#same company


class Employee:
    dept='sales'
    compname='IBM'
    def setvalue(self,id,fname,lname,age,salary):
        self.id=id
        self.fname=fname
        self.lname=lname
        self.age=age
        self.salary=salary

    def printvalue(self):
        print(self.id,self.fname,self.lname,Employee.dept,self.salary,Employee.compname)

employee1=Employee()
employee1.setvalue(101,'nafi','t',21,1000)
employee1.printvalue()

employee2=Employee()
employee2.setvalue(102,'safvan','k',22,1500)
employee2.printvalue()

employee3=Employee()
employee3.setvalue(103,'rinshad','p',24,2300)
employee3.printvalue()

employee4=Employee()
employee4.setvalue(104,'sherbeen','v',23,2560)
employee4.printvalue()

employee5=Employee()
employee5.setvalue(105,'rishana','v',24,500)
employee5.printvalue()