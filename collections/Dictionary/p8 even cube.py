#create a dictionary of even numbers from 2 to 10 and their cubes

dic={}
for i in range(2,11,2):
    # if i%2==0:
        dic[i]=i**3
print(dic)


