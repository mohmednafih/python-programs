#1 to 25 even numbers print even odd numbers print odd

lst=[(i,'even') if i%2==0 else (i,'odd') for i in range(1,26)]
print(lst)
