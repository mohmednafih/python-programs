#create a dic with the countries and their capitals
#remove a country
#add a country
# print downwrd

dic={'india':'new delhi','france':'paris','japan':'tokyo','china':'honkong'}
print(dic)
dic.pop('france')
print(dic)
dic['spain']='barcelona'
print(dic)
for i in dic:
    print(i,":",dic[i])