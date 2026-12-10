#5. lst=[-5,-2,-3,-8] convert all into positive

# lst=[-5,-2,-3,-8]
# f=list(map(lambda num:num*-1,lst))
# print(f)



#another method (using absolute function)
lst=[-5,-2,-3,-8]
f=list(map(lambda num:abs(num),lst))
print(f)