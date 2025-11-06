import math
x = int(input('enter a number: '))
try:
    if x>=0:
        print(math.sqrt(x))
    elif x<0:
        raise ValueError('invalid number')
finally:
    print('Good bye')