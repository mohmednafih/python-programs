#read a datas in a file and write the data in another file

f=open('p11 copy','r')
f1=open('p11 copy1','w')
for i in f:
    f1.write(i)