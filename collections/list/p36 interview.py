#?whenever a series is increasing or decreasing print those numbers


lst=[1,3,6,5,3,2,5,6,7,8,7,5,4,8,9,13,15,10,7,5,8,9]

for i in range(len(lst)-1):
    if lst[i-1]>lst[i]<lst[i+1] or lst[i-1]<lst[i]>lst[i+1]:
        print(lst[i])
