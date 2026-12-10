# 1-SUM OF EVEN DIGITS
#
# num=int(input("enter a number:"))
# sum=0
# while num!=0:
#      digit=num%10
#      if digit%2==0:
#          sum+=digit
#      num=num//10
# print(sum)


#2-PRODUCT OF ODD DIGITS
num=int(input("enter a number:"))
sum=1
while num>0:
    digit=num%10
    num = num // 10
    if digit%2!=0:
        sum=sum*digit

    digit+=1
print(sum)









