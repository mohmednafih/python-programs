# 2.weather reporter

def weather(temp):
    if temp>30:
        print("It's a hot day! Stay hydrated")
    elif 20<=temp<=30:
        print("Nice and warm outside!")
    else:
        print("It's a bit chill today!")
weather(19)