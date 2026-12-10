# factorial of a number method 2
def fact(num):
    fact=1
    for i in range(1,num+1):
        fact*=i
    print(fact)
fact(5)