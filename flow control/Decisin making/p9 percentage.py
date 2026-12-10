#calculate percentage
total_class=int(input("enter total number of class conducted:"))
attended_class=int(input("enter attended class of the student:"))
percentage=(attended_class/total_class)*100
if percentage>=75:
    print(f"the student percentage is {percentage} eligible for exam")
else:
    print(f"the student percentage is {percentage} not eligible for exam")