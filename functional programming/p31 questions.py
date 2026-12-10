#1- 1-1000 elements diviblbe by 7

lst=[i for i in range(1,1001) if i%7==0]
print(lst)

#2- 1- 1000 elements list divisible by 5 and 2 count

lst1=[i for i in range(1,1001) if i%5==0 and i%2==0]
print(len(lst1))


#3- 1- 1000 elements , 3 appears collect

lst2=[i for i in range(1,1001) if '3' in str(i)]
print(lst2)

#4- string='practice list comprehension problems to drill your head'

#count the vowels
string='practice list comprehension problems to drill your head'
vowels='aeiouAEIOU'
lst3=[i for i in string if i in vowels]
print(len(lst3))

#count the number of consonents
string='practice list comprehension problems to drill your head'
vowels='aeiou AEIOU'
lst4=[i for i in string if i not in vowels]
print(len(lst4))

#count the number of spaces
string='practice list comprehension problems to drill your head'
space=' '
lst5=[i for i in string if i in space]
print(len(lst5))

# count each words count
string='practice list comprehension problems to drill your head'
word=string.split()
dic={}
for i in word:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
print(dic)


#words count length above 3 words collect
string='practice list comprehension problems to drill your head'
data=string.split()
lst6=[i for i in data if len(i)>3]
print(lst6)


string='practice list comprehension problems to drill your head'
word=string.split()
dic={}
for i in word:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
    print(dic)