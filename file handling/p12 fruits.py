# read a data in a file and write the data in another file

f=open('p12 fruits','r')
f1=open('p12 fruits1','w')
for i in f:
    if i not in 'apple\n':
        f1.write(i)