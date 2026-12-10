#4. temp=[0,20,30,40] convert celcius to farenheit

temp=[0,20,30,40]
f=list(map(lambda num:(num*9/5+32),temp))
print(f)