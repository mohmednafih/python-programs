#print not vowels count

string='luminar technolab'
vowels='aeiouAEIOU'
lst=[]
for i in string:
    if i not in vowels:
        lst.append(i)
print(lst)
print(len(lst))