#2-Favourite movie

movie=["james","runway","cid moosa","big b","Joker"]
new=input("enter a new movie:")
movie.append(new)
print(movie)

new2=input("enter a movie you want to remove:")
movie.remove(new2)
print(movie)

new3=int(input("enter a index:"))
new4=input("insert a movie")
movie.insert(new3,new4)
print(movie)