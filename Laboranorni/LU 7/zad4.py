class Vehicle:
    def __init__(self,broi_kolela, model, color):
        self.broi_kolela=broi_kolela
        self.model=model
        self.color=color

    def print_info(self):
        print(f"The car has {self.broi_kolela} wheeels, the model is {self.model}, the colour is {self.color}")
class LuxuryCar(Vehicle):
    def __init__(self,broi_kolela, model,color, passengers):
        super().__init__(broi_kolela, model,color)
        self.passengers=passengers
    def print_info(self):
        super().print_info()
        print(f"The luxury car has {self.passengers} passengers")
class SportsCar(Vehicle):
    def __init__(self,broi_kolela, model,color, loadlimit):
        super().__init__(broi_kolela, model,color)
        self.loadlimit=loadlimit
    def print_info(self):
        super().print_info()
        print(f"Sports car has {self.loadlimit} loadlimit")
lux1 = input().split()
lux2 = input().split()
sports1 = input().split()
sports2 = input().split()
car1=LuxuryCar(int(lux1[0]), lux1[1], lux1[2], int(lux1[3]))
car2=LuxuryCar(int(lux2[0]), lux2[1], lux2[2], int(lux2[3]))
car3=SportsCar(int(sports1[0]), sports1[1], sports1[2], int(sports1[3]))
car4=SportsCar(int(sports2[0]), sports2[1], sports2[2], int(sports2[3]))
car1.print_info()
car2.print_info()
car3.print_info()
car4.print_info()