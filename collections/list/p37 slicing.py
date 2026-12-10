#Slicing (start:stop)

lst=[10,15,20,25,30,35,40,45,50,55,60,65,70,75,90,100]
print(lst[1:6])
print(lst[3:7])

#(start:stop:step)
#if we add another value it called step (increment or decrement)

print(lst[1:5:2])
print(lst[2:10:3])

print(lst[2::2])  #it started with 2 and print to end last 2 is step(increment)

print(lst[:8:2]) #it started with 0th index and ending 7th index add 2

print(lst[::3]) #no start and stop only step so,it print full list but print only add with 3


#negative index

print(lst[-1:-8]) #this is not working so this work right to left so this is not working

print(lst[-4:-1]) #this is working so this work left to right