# vowels count  print range condition
# str='luminartechnolab'
# vowels='aeiouAEIOU'
# lst=[i for i in str if i in vowels]
# print(lst)


#consonents

# str='luminartechnolab'
# vowels='aeiouAEIOU'
# lst=[i for i in str if i not in vowels]
# print(lst)


#remove duplicates
# lst=[10,30,40,50,50,20,30,40,60]
# lst1=[]
# lst2=[lst1.append(i) for i in lst if i not in lst1]
# print(lst1)
# #



# lst=['apple','banana','cat']
# f=list(map(lambda s:len(s),lst))
# print(f)


# lst=[1,2,5,10,20,36,50,70,80]
# f=list(filter(lambda  num:num%3==0 and num%5==0,lst))
# print(lst)


# lst=[1,2,3,4,5]
# f=list(map(lambda num:num*-1 if num%2==0 else num,lst))
# print(f)

# lst = ["python", "java", "sql", "javascript"]
# f=list(filter(lambda a:len(a)>4,lst))
# print(f)

# lst=[[1, 2],[3, 4],[5, 6]]
# lst1=[i[j]for i in lst for j in range(len(i))]
# print(lst1)

# lst=[i for i in range(1,101) for j in range(2,i) if i%j==0]
# print(lst)

# lst = [1, 2, 3, 4, 5]
# lst1=[(i,i**2) for i in lst]
# print(lst1)


# str='luminar technolab'
# vowels='aeiou'
# lst=[i for i in str if i  in vowels]
# print(lst)
#

lst=[10,30,40,50,50,20,30,40,60]
lst1=[]
lst=[lst1.append(i) for i in lst if i not in lst1]
print(lst1)