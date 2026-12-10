def armstrong():
    num=int(input("enter a number:"))
    sum=0
    power=len(str(num))
    temp=num
    while num>0:
        digit=num%10
        sum+=digit**power
        num=num//10
    if sum==temp:
        print("armstrong")
    else:
        print("not")
armstrong()