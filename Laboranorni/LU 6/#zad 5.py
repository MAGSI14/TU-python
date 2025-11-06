#zad 5
class Arithmetics():
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2
    def printValue(self):
        print(f'Number 1 = {self.num1}')
        print(f'Number 2 = {self.num2}')
    def suma(self):
        return self.num1 + self.num2
    def razlika(self):
        return self.num1 - self.num2
    def proizvedenie(self):
        return self.num1 * self.num2
    def chasno(self):
        if self.num2 != 0:
            return self.num1/self.num2
number1 = int(input('Enter number 1: '))
number2 = int(input('Enter number 2: '))
newArithmetic = Arithmetics(number1, number2)
newArithmetic.printValue()
print(newArithmetic.suma())
print(newArithmetic.razlika())
print(newArithmetic.proizvedenie())
print(newArithmetic.chasno())
