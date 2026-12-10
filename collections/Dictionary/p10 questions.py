#1.charachter that most appears

string='banana'
dic={}
for i in string:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1

max_key=max(dic,key=dic.get)
print("key:",max_key)
print("values:",dic[max_key])






#simply method for highest value
#
# dic={'a':10,'b':25,'c':12,'d':45,'e':30}
# print(max(dic.values()))

# #print highest key
#
# print(max(dic,key=dic.get))

#
# #another method

# max_key=max(dic,key=dic.get)
# print("key",max_key)
# print("values",dic[max_key])
