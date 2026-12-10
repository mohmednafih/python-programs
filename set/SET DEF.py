#SET
#1-how to define?

st={1,2,3}



#2.it support heterogenous data

st1={2,10.5,20,'bigdata','ml',True,False}
print(st)

#3-it insertion order not preserved


#4-it not support duplicated values
st={10,20,10,10,20,56,56,8,9,8,'bigdata','bigdata'}
print(st)


#5-set is mutable

#print unique values----Easy Method
lst=[10,10,20,25,2,5,40,80,20]
st=set(lst)
print(st)

lst=list(st)
print(lst)
