#4 zad
class Number:
    def __init__(self, number):
        self.number = number
    def printValue(self):
        print(f'The number is {self.number}')
    def vtoraStepen(self):
        print(f'The number^2 = {self.number**2}')
    def tretaStepen(self):
        print(f'The number^3 = {self.number**3}')
num = int(input('Énter a number: '))
newNumber = Number(num)
newNumber.printValue()
newNumber.vtoraStepen()
newNumber.tretaStepen()
    
