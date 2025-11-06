# 11 zad
numberOfPeople = int(input('Enter number of people: '))
jackets = int(input('Enter how many jackets are needed: '))
helmets = int(input('Enter how many helmets are needed: '))
shoes = int(input('Enter how many pairs of shoes are needed: '))
totalPrice = 1.2*numberOfPeople*(jackets*120 + helmets*75 + shoes*299.90)
print("They have to pay %.2f" %totalPrice)