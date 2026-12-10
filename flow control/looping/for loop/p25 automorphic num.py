num=int(input("enter a number:"))
temp=num
square=num**2
digit=1
while num>0:#25
    digit=digit*10

    digit=square%digit
    num = num // 10
if digit==temp:
    print(temp,"is an automorphic number")
else:
    print(temp,"not automorphic number")