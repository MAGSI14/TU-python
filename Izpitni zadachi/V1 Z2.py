class Shoes:
    def __init__(self, brand, price, color, size, quantity):
        self.brand = brand
        self.price = price
        self.color = color
        self.size = size
        self.quantity = quantity

    def Sale(self, quantity):
        self.quantity-=quantity

    def Purchase(self, quantity):
        self.quantity += quantity

    def printf(self):
        print(self.brand,self.price,self.color,self.size)

shoes_list = []
for i in range(7):
    brand = input('Brand: ')
    price = float(input('Price: '))
    color = input('Color: ')
    size = input('Size: ')
    quantity = int(input('Quantity: '))
    shoe = Shoes(brand, price, color, size, quantity)
    shoes_list.append(shoe)

def sort_price(shoes_list):
    shoes_list_price = sorted(shoes_list, key = lambda shoe : shoe.price,  reverse=True)
    return shoes_list_price

def shoes_searching(shoes_list, brand, size):
    average_price = sum(shoe.price for shoe in shoes_list)/len(shoes_list)
    search_results = [shoe for shoe in shoes_list if shoe.brand == brand and shoe.size == size and shoe.price <= average_price]
    return search_results

def cheapest_shoes(shoes_list, color):
    search_color = [shoe for shoe in shoes_list if shoe.color == color]
    if len(search_color) == 0:
        print('color is not available')
    else:
        sorted_price_shoes = sorted(search_color, key = lambda shoe : shoe.price)
        return sorted_price_shoes[0]
    
def delete_shoes(shoes_list, brand):
    shoes_list = [shoe for shoe in shoes_list if shoe.brand != brand]
    return shoes_list
    



    
