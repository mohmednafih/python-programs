#5.Age category

def group(age):
    if age<13:
        print("Child")
    elif 13<=age<=19:
        print("Teenager")
    elif 20<=age<=59:
        print("Adult")
    else:
        print("Senior Citizen")
group(25)
group(12)
group(17)
group(76)