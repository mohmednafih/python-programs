#6.area calculator

def area(shape,value1=0,value2=0):
    if shape=='circle':
        print('area=',3.14*value1**2)
    elif shape=='rectangle':
        print('area=',value1*value2)
    elif shape=='square':
        print('area=',value1*2)
area('circle',65)
area('rectangle',12,20)
area('square',20,0)