#3 methods for file handling
#add some values into another dictionary in a file (eg:set il oru file) and read the value
# another dictionary another python file


#method1
f=open('C:\\Users\\LENOVO\\PycharmProjects\\Dsjunebatch\\set\\cource','r')
for i in f:
    print(i)

#method2
f=open(r"C:\Users\LENOVO\PycharmProjects\Dsjunebatch\set\cource")
for i in f:
    print(i)

#method3
f=open(r"C:/Users/LENOVO/PycharmProjects/Dsjunebatch/set/cource")
for i in f:
    print(i)
