#1. count the number of uppercase and lowercase letters in a string
#input= PyTHon123

# string=("PyTHon123")
# upper=0
# lower=0
# for i in string:
#     if i.isupper():
#         upper+=1
#     elif i.islower():
#         lower+=1
#
# print("upper_case count is:",upper)
# print("lower_case count is:",lower)

#2.count the number of digits in a string
#input=Abc12345

# string="Abc12345"
# count=0
# for i in string:
#     if i.isdigit():
#         count+=1
# print("digit_count is:",count)

#3.check whether a string is palindrome
#input=madam

# string="madam"
# rev=string[::-1]
# if rev==string:
#     print("palindrome")
# else:
#     print("not palindrome")

#4.count the occurrence of a given character
#input= string=programming character=g

# string="programming"
# count=0
# for i in string:
#     if i=="g":
#         count+=1
#     else:
#         count=1
# print("g count is:",count)

#5.find the first occurrence of a given character
#input= string=programming character=r

# string="programming"
# g="r"
# lst=list(string)
#
# for i in range(len(lst)):
#     if g==lst[i]:
#         print(i)
#         break

#6.print characters even indices
#input=python

# string='python'
# for i in range(len(string)):
#     if i%2==0:
#         print(string[i])

#7.remove all spaces from a string
#input= python is easy

# string="python is easy"
# for i in string:
#     if i!=' ':
#       print(i,end="")

#8.print only numeric characters
#input= Ab12Cd345

# string='Ab12Cd345'
# for i in string:
#     if i.isdigit():
#         print(i,end=' ')


#9. count how many times each vowels appears
#input= education

# string='education'
# dic={}
# vowels='aeiou'
# for i in string:
#     if i in vowels:
#         if i not in dic:
#             dic[i]=1
#         else:
#             dic[i]+=1
# for k,v in dic.items():


#10.remove all digits from a string
#input=Py123thon45

# string='Py123thon45'
# for i in string:
#     if not i.isdigit():
#         print(i,end='')

#11.compres  a string (example:aaabbbc -> a3b2c1)
#input= aaabbcccc

string='aaabbcccc'
dic={}
for i in string:
    if i not in dic:
        dic[i]=1
    else:
        dic[i]+=1
for k,v in dic.items():
   print(f"{k}{v}",end='')




#12.find the first non-repeating character in a string
#input=swiss








