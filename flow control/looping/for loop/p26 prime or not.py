lower=int(input("enter a number:"))
upper=int(input("enter a number:"))

for i in range(lower,upper+1):
    prime=0
    if i<2:
        continue
    for j in range(2,i):

      if i % j ==0:
          prime=1
          break

    if prime==0:
        print(i)