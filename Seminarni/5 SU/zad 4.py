import math
class Shape:
    def __init__(self, type):
        self.type = type
    def lice():
        S = 0
class Square(Shape):
    def __init__(self, type, a):
        super().__init__(type)
        self.a = a
    def lice(self):
         return self.a**2
class Circle(Shape):
    def __init__(self, type, radius):
        super().__init__(type)
        self.radius = radius
    def lice(self):
        return math.pi*(self.radius**2)

try:
    shape = input('Enter a shape: ')
    measurements = int(input('Enter a measurement: '))
    if shape == 'Square':
        newShape = Square('Square', measurements)
        print(newShape.lice())
    elif shape == 'Circle':
        newShape = Circle('Circle', measurements)
        print(newShape.lice())
    else:
        raise Exception('You didnt enter a correct shape!')
except ValueError:
    print('You entered unuseful number!')

