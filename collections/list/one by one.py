#print one by one
# lst=[10,15,20,25,30,35,40,45,50,55,60]
# for i in lst:
#     print(i)

# we want to print one by one we pass a for loop like this it called (list iteration)



# lst=[]
# for i in range(10,75):
#     if i%2==1:
#         lst.append(i)
# print(lst)

# string='luminartechnolab'
# vowels='aeiou'
# lst=[]
# for i in string:
#     if i  not in vowels:
#         lst.append(i)
# print(lst)
# print(len(lst))

# lst=[52,25,69,89,78]
# lst.sort()
# print(f"the mark list is",lst)
# print(f"highest mark is",max(lst))
# print(f"lowest mark is",min(lst))
# lst.pop(0)
# print(lst)


# shop=["milk","bread","egg","ice"]
# shop.extend(["snickers"])
# remove=["egg","bread"]
# for i in shop:
#     shop.remove(i)
# print(shop)


# lst=['orange','milk','pinapple','sugar','egg']
# shortest=lst[0]
# for i in lst:
#     if len(i)<len(shortest):
#         shortest=i
# print(shortest)

# lst=['orange','ai','milk','pinapple','sugar','egg']
# shortest=lst[0]
# for i in lst:
#     if len(i)<len(shortest):
#         shortest=i
# print(shortest)

# lst=[1,2,8,96,10,6,58,70,25,69]
# lst.sort()
# print(lst)


# lst=[1,2,3,4,5,6,7,8,9,10]
# element=num=int(input("enter a number:"))
# for i in lst:
#     for j in lst:
#         if i==j:
#             continue
#         if i + j==element:
#             print(i,j)

lst1=[]
lst=[10,30,15,4,7,14,20]
result=sum(lst)
for i in lst:
    res=result-i
    lst1.append(res)
print(lst1)


