#4.fruit price checker

def price(fruit):
    if fruit=="apple":
        print("Price:100/kg")
    elif fruit=="banana":
        print("Price:50/kg")
    elif fruit=="mango":
        print("Price:120/kg")
    else:
        print("Not available")

price("apple")
price("banana")
price("mango")
price("grape")