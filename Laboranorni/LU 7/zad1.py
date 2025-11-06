class Building:
    def __init__(self, height, area, adress):
        self.height = height
        self.area = area
        self.adress = adress
    def Show(height, area, adress):
        print(f'The height is {height}, the area of the building is {area}, the adress of the building is {adress}')
class House(Building):
    def __init__(self, height, area, adress, stores, owner):
        super().__init__(height, area, adress)
        self.stores = stores
        self.owner = owner
    def Show(height, area, adress, stores, owner):
        return super().Show(area, adress), print(f'It has {stores} stores, and the name of the owner is {owner}.')
    #def TheBiggestHouse(self, height, stores, houses):
        



