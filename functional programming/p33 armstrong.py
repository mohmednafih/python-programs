#armstrong numbers
armstrong=[]
for i in range(1,10001):
    temp=i
    digit=len(str(i))
    total=0
    while temp>0:
        data=temp%10
        total=total+data**digit
        temp//=10

    if total==i:
        armstrong.append(i)
print(armstrong)
print(sum(armstrong))
print("average",sum(armstrong)/len(armstrong))
print(max(armstrong))
print(min(armstrong))




