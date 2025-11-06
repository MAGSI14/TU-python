# OBEKTI I KLASOVE
class MyFirstClass:
    x = 5
MyFirstObject = MyFirstClass()
print(MyFirstClass.x)
print(MyFirstObject.x) # ^i po dvata nachina dostupvame do atributa

# KONSTRUKTORI
class Person:
    def __init__(self, name, age): #naricha se inicializirasht konstruktor
        self.name = name
        self.age = age
        self.__w = 10 #chasten/private atribut; bez get i set ne mojem da go dostupim izvun klasa
    def greetings(self):
        print('Hello, my name is '+ self.name)
MyPerson = Person('Ivan', 35)
print(MyPerson.name)
print(MyPerson.age)
print(MyPerson.name, MyPerson.age)
MyPerson.greetings()
MyPerson.name = 'Magdalena' # promqna na stoinost na public atribut
MyPerson.greetings()
del MyPerson.name # iztrivane na stoinost na atributa
del MyPerson #iztriva obekta/ instanciqta ot klasa Person

# GET I SET
class Car:
    car_type = 'sports'
    def __init__(self, colour):
        self.__colour = colour # .__PROMENLIVA znachi private promenliva i moje da se dostupva samo s get i set
    def print_car(self):
        print(self.__colour, '\t', self.car_type)
    def get_colour(self):
        return self.__colour
    def set_colour(self, colour):
        self.__colour = colour
car = Car('yellow') 
car.print_car()
car.__colour = 'black'# ne se promenq stoinostta
car.print_car()
print(car.__colour) #ne moje da se promeni
car.set_colour('green') # setter
print(car.get_colour()) #getter
car.print_car()

# PRAZEN KLAS
class Person1:
    pass

# NASLEDQVANE - imame bazov, osnoven klas i dushteren, naslednik
# atributitte ot oosnovniq klas se onasledqvat ot naslednika
class Person2:
    def __init__(self, fname, lname):
        self.firstname = fname
        self.lastname = lname
    def printName(self):
        print(self.firstname, self.lastname)
    def __str__(self): # override na ToString metoda
        return f'{self.firstname}{self.lastname}'
NextPerson = Person2('Magdalena', 'Kozhuharska')
NextPerson.printName()
person1 = Person2('Polina ', 'Koleva')
print(person1)
class Student(Person2): # naslednik; v skobite se oboznachava koi klas onasledqva 
    def __init__(self, fname, lname, year):
        Person.__init__(self, fname, lname) # vzemame atributite ot osnovniq klas; vmesto Person moje da se napishe super().__init__(fname, lname)
        self.graduationYear = year
    def welcome(self):
        print('Welcome', self.fname, " ", self.lname, " to the class of ", self.graduationYear)
student = Student()
student.welcome()