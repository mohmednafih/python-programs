#7.Password strength checker

def check():
    password=input("enter a password:")
    length=len(password)
    if length<=6:
        print("Weak")
    elif 6<=length<=10:
        print("Medium")
    else:
        print("Strong")
check()