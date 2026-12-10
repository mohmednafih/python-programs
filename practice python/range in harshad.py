#range of harshad

for i in range(11,101):
    temp=i
    sum=0
    while temp>0:
        digit=temp%10
        sum=sum+digit
        temp=temp//10
    if i%sum==0:
        print(i)


