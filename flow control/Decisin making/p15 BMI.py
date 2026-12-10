#calculate BMI
height=float(input("enter your height:"))
weight=float(input("enter your weight:"))
bmi=weight/(height**2)
print("your bmi is",bmi)

if bmi<=18.5:
    print("you are underweight")
elif bmi>18.5 and bmi<=25:
    print("you are normal")
elif bmi>=25 and bmi<=30:
    print("you are overweight")
else:
    print("you are obese")

#elif 18.5<=bmi<25:
#elif 25<=bmi<30: if you want do like this
