# 3.grade evaluator

def grade(mark):
    if 90<=mark<=100:
        print("your grade is A")
    elif 75<=mark<=89:
        print("your grade is B")
    elif 50<=mark<=74:
        print("your grade is C")
    else:
        print("Fail")

grade(50)