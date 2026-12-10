#print vowels count

string='luminar technolab'
vowels='aeiou'
lst=[]
for i in string:
    if i in vowels:
        lst.append(i)
print(lst)
print(len(lst))