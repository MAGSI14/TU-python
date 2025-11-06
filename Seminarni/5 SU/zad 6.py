class TriangleChecker:
    def __init__(self, sides):
        self.sides = sides

    def is_triangle(self):
        if not all(isinstance(side, (int, float)) for side in self.sides):
            return "You should enter only numbers!"
        if not all(side > 0 for side in self.sides):
            return "Nothing's gonna work!"
        a, b, c = sorted(self.sides) 
        if a + b > c:
            return "You can make a triangle!"
        else:
            return "You can't make a triangle."
try:

    a = float(input("Enter a: "))
    b = float(input("Enter b: "))
    c = float(input("Enter c: "))
    checker = TriangleChecker([a, b, c])
    result = checker.is_triangle()
    print(result)

except ValueError:
    print("You should enter valid numbers!")