#interview type questions
#1.find pairs

lst=[1,2,3,4,5,6,7,8,9,10]
element=int(input("enter your element:"))
for i in lst:
    for j in lst:
        if i==j:
            continue
        if i + j == element:
            print(i,j)




