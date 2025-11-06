from .sum import sum
from .razlika import razlika
from .umnoojenie import umnojenie
from .delenie import delenie 
#v __init__ file v papka calculator

# izvum papkata vuv fail
a = int(input('enter a = '))
b = int(input('enter b = '))
command = input('What do you want to do? ')
if command == 'subirane':
    print(sum(a, b))
elif command == 'izvajdane':
    print(razlika(a, b))
elif command == 'umnojenie':
    print(umnojenie(a, b))
elif command == 'delenie':
    if b<0:
        raise ValueError('Cannot divide by zero')
    else:
        print(delenie(a,b))