class ClothesShop:
    def __init__(self, id, type, brand, price, quantity):
        self.id = id
        self.type = type
        self.brand = brand
        self.price = price
        self.quantity = quantity
    def clothes_info(self):
        print(f'{self.id}, {self.type}, {self.brand}, {self.price}, {self.quantity}')
    def change_price(self):
        self.price = float(input())
    def change_qty(self):
        self.quantity = int(input())

clothes_list = []
for i in range(3):
    id = int(input())
    type = input()
    brand = input()
    price = float(input())
    quantity = int(input())
    instance = ClothesShop(id, type, brand, price, quantity)
    clothes_list.append(instance)

def search_by_id(clothes_list, id):
    for i in clothes_list:
        if i.id == id:
            i.clothes_info()

def search_by_brand(clothes_list, brand):
    sort_by_brand = [x for x in clothes_list if x.brand == brand]
    for i in sort_by_brand:
        print(i)

def sell_clothe_by_id(clothes_list, id, num):
    for i in clothes_list:
        if i.id == id:
            if i.quantity >= num : 
                print('Succesful')
                i.quantity -= num
            else:
                print('Not enough')
        else:
            print('there is no such product')
