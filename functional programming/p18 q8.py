#8. lst=['apple','orange','mango','watermelon','banana'] words with more than 5 charachters

lst=['apple','orange','mango','watermelon','banana']
f=list(filter(lambda a:len(a)>5,lst))
print(f)