#maximum tempreature

f=open(r"C:\Users\LENOVO\Downloads\temper.txt")
dic={}
for i in f:
    data=i.strip('\n').split(',')
    dist=data[0]
    temp=data[1]
    if dist not in dic:
        dic[dist]=temp
    else:
        temp0=dic[dist]
        if temp>temp0:
            dic[dist]=temp

for k,v in dic.items():
    print(k,":",v)


