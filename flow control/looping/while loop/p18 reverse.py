#reverse of a number we can collect a last digit of a number do (153%10) then we want to remove 3 do (153//10) it means floor division,it is
#remove decimal part of a number and stay only there in the integer numbers

num=int(input("enter a number:"))
rev=0
while num!=0:
    digit=num%10
    rev=(rev*10)+digit
    num//=10

print(rev)
