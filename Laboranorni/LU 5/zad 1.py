def square(a):
    lice = a*a
    return lice
def rectangle(a, b):
    lice = a*b
    return lice
def triangle(a,b):
    lice = (a*b)/2
    return lice
shape = input('What is the shape of the object? - ')
if shape == 'square':
    a = int(input('a= '))
    print(f'S = {square(a)}')
elif shape == 'rectangle':
    a = int(input('a= '))
    b = int(input('b= '))
    print(f'S = {rectangle(a,b)}')
elif shape == 'triangle':
    a = int(input('a= '))
    b = int(input('b= '))
    print(f'S = {triangle(a,b)}')
else:
    print('Cant calculate that rn')