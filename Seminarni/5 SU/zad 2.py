import random
class Object:
    def __init__(self, value):
        self.value = value
def newList(n):
    list = []
    odd = 1
    for i in range(n):
        obj = Object(odd)
        list.append(obj)
        odd +=2
try:
    objects = int(input('Enter number of objects: '))
    if objects <= 0:
        print('You have to enter a number > 0')
    listOfObj = newList(objects)
    print('Created objects: ')
    k = 1
    for i in listOfObj:
        print(k + ': ' + i)
except ValueError:
    print('Error')
    
        