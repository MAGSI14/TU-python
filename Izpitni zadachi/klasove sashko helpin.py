class Shoes:
    def __init__(self, brand, price, color, size, quantity):
        self.brand = brand
        self.price = price
        self.color = color
        self.size = size
        self.quantity = quantity
    def Sale (self, quantity):
        self.quantity-=quantity
    def Purchase (self, quantity):
        self.quantity += quantity

shoes1 = Shoes('Nike', 150, 'white', 42, 2)
shoes2 = Shoes('Adibas', 20, 'black', 35, 22)
shoes3 = Shoes('Adidas', 180, 'blue', 29, 4)
shoes4 = Shoes('Puma', 122, 'red', 36, 5)
shoes5 = Shoes('Nike', 190, 'blueish', 38, 1)
shoes6 = Shoes('Champion', 200, 'white', 41, 8)
shoes7 = Shoes('Fila', 150, 'red', 39, 4)
shoes_list = [shoes1, shoes2, shoes3, shoes4, shoes5, shoes6, shoes7]

def sort_price(shoes_list):
    sorted_list = sorted(shoes_list, key=lambda x: x.price, reverse=True)
    for x in sorted_list:
        print(f'{x.brand}, {x.price}, {x.color}, {x. size}, {x.quantity}')

def shoes_searching(shoes_list, brand, size):
    result_list = []
    srednoaritmetichno = 0
    for shoe in shoes_list:
        srednoaritmetichno += shoe.price
    srednoaritmetichno /= len(shoes_list)
    for shoe in shoes_list:
        if shoe.brand == brand and shoe.size == size and shoe.price < srednoaritmetichno:
            result_list.append(shoe)
    return result_list

def cheapest_shoes(shoes_list, color):
    shoes_evtinjos = []
    shoesS = []
    for shoe in shoes_list:
        if shoe.color == color:
            shoes_evtinjos.append(shoe)
    if len(shoes_evtinjos) == 0:
        print('color is not available')
    else:
        shoesS = sorted(shoes_evtinjos, key=lambda x: x.price)
        print(f'{shoesS[0].brand}, {shoesS[0].price}, {shoesS[0].color}, {shoesS[0].size}, {shoesS[0].quantity}')
def delete_shoes(shoes_list, brand):
    shoes_list[:] = [shoe for shoe in shoes_list if shoe.brand != brand]

            


