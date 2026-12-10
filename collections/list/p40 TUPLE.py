#TUPLE
#Properties of tuple

#1-define like this
tu=() #empty list
tu1=(10,20,30,40,5,60,70,5) #it define like this
print(tu1)

#2-Support hetrogneous data
tu2=(10,10.5,'bigdata','ml',True,False) #all data are printed so this is hetrogenous data
print(tu2)

#3-Support duplicates values
tu3=(10,20,25,10,20,25,'bigdata','bigdata',10,) #it support duplicate values
print(tu3)

#4-Insertion order is preserved
tu4=(10,20,30,40,50,60,70,80,90) #print the output is we entered order so insertion order is preserved
print(tu4)

#5- Immutable
#we can't change or update a value in tuple so,tuple is immutable