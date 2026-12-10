#calculation of grade
sub1=int(input("enter the subject 1 mark:"))
sub2=int(input("enter the subject 2 mark:"))
sub3=int(input("enter the subject 3 mark:"))
sub4=int(input("enter the subject 4 mark:"))

total=sub1+sub2+sub3+sub4
print("the total mark is",total)
if total>=180:
    print("the student score is A+")
elif total>=160 and total<=179:
    print("the student score is A")
elif total>=140 and total<=159:
    print("the student score is B+")
elif total>=120 and total<=139:
    print("the student score is B")
elif total>=100 and total<=119:
    print("the student score is C+")

else:
    print("the student is fail")
