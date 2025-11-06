# zad 1
class Person:
    def __init__(self, name, family, age, nationality):
        self.name = name
        self.family = family
        self.age = age
        self.nationality = nationality
    def printInfo(self):
        print(self.name, self.family, ' is ', self.nationality)
newPerson = Person('Magdalena', 'Kozhuharska', 19, 'Bulgarian')
newPerson.printInfo()

#zad 2
class Student(Person):
    def __init__(self, name, family, age, nationality, university, yearOfStudy):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.yearOfStudy = yearOfStudy
    def printInfo(self):
        super().printInfo(), print('She studies in ', self.university,',' , self.yearOfStudy)
newStudent = Student(newPerson.name, newPerson.family, newPerson.age, newPerson.nationality, 'TU', 2024)
newStudent.printInfo()

#zad 3
class Lecturer(Person):
    def __init__(self, name, family, age, nationality, university, experience):
        super().__init__(name, family, age, nationality)
        self.university = university
        self.experience  = experience
    def printInfo(self):
         super().printInfo(), print('She have been working at', self.university, 'for ', self.experience, 'years')
newLecturer = Lecturer('Petya', 'Blagoeva', 33, 'Bulgarian', 'TU', 15)
newLecturer.printInfo()