#Set Operation

#1-Union
#2-Intersection
#3-Difference


#1-Union (collab 2 set)
st1={1,2,3,4,5,6,7,8,9,10}
st2={6,7,8,9,10,11,12,13,14,15}
st3=st1.union(st2)
print(st3)

#2-Intersection (common values in 2 Set)
st1={1,2,3,4,5,6,7,8,9,10}
st2={6,7,8,9,10,11,12,13,14,15}
st3=st1.intersection(st2)
print(st3)

#3-Difference
st1={1,2,3,4,5,6,7,8,9,10}
st2={6,7,8,9,10,11,12,13,14,15}
st3=st1.difference(st2)
print(st3)
     #or
st4=st2-st1 #(- use cheyyam)
print(st4)