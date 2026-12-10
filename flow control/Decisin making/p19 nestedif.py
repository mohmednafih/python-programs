#1-example of nested if
# num1=int(input("enter first number:"))
# num2=int(input("enter second number:"))
# num3=int(input("enter third number:"))
#
# if num1>num2 and num1>num3:
#     if num2>num3:
#         print("num2 is second largest")
#     else:
#         print("num3 is second largest")
# elif num2>num1 and num2>num3:
#     if num1>num3:
#       print("num1 is second largest")
#     else:
#         print("num3 is second largest")
# else:
#     if num1>num2:
#         print("num1 is second largest")
#     else:
#         print("num2 is second largest")

#2-age calculation

#current year
#current month
#current day

#birth year
#birth month
#birthday

current_year=int(input("enter current year:"))
current_month=int(input("enter current month:"))
current_day=int(input("enter current day:"))
birth_year=int(input("enter your birth year:"))
birth_month=int(input("enter your birth month:"))
birth_day=int(input("enter your birth day:"))

age=current_year-birth_year

if current_year>=birth_year:
    if current_month>=birth_month:
        if current_day>=birth_day:
            print(f"your age is {age}")      
    else:
        print(f"your age is {age-1}")
else:
    print("invalid age")



