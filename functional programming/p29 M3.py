#1 to 50 1 to 15 curresponding small 16 to 35 medium 36 to large

lst=[(i,'small') if i<=15 else (i,'medium') if 16<=i<=35 else (i,'large') for i in range(1,51)]
print(lst)


