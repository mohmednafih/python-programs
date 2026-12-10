#1-Shopping Cart

cart=[]
item=''
while item!="done":
    item=input("enter a item:")
    if item=="done":
        break
    cart.append(item)
print(cart)