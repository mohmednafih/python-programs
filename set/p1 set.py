#1-sum
st={10,15,20,7,3,5,20,25,50}  #duplicates values not supported
print(sum(st))


#2-Max
st={10,15,20,7,3,5,20,25,50}
print(max(st))

#3-Min
st={10,15,20,7,3,5,20,25,50}
print(min(st))

#4-count
st={10,15,20,7,3,5,20,25,50}
print(len(st))


#Add values into set
#add
st={10,15,20,7,3,5,20,25,50}  #insertion order not preserved,so store different position
st.add(100)
st.add(35)
print(st)


#Add multiple values into set
#update
st={10,15,20,7,3,5,20,25,50}
st.update([41,42,45,85,98])
print(st)


#Remove a value
#remove
#discard (another function)
st={10,15,20,7,3,5,20,25,50}
st.remove(10)
st.remove(50)
print(st)

#pop
st={10,15,20,7,3,5,25,50}  #random element removed
st.pop()
print(st)

#discard
st={10,15,20,7,3,5,20,25,50}
st.discard(20)
print(st)