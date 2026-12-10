#read line by line,#count the number of lines,print the file contents in uppercase,find the longest line

f=open('p4 count','r')
count=0
longest=0
data=''
for i in f:
    print(i.upper())
    count += 1
    temp=len(i)
    if temp>longest:
        longest=temp
        data=i

print("longest line is=",longest)
print("longest line is=",data.upper())
print("total count is=",count)
