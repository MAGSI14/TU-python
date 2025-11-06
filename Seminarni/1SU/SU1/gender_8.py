#8 9 11 12
#8 zad
gender = input('Enter gender: ')
bankAcc = 0
obikolka = 0
if gender == 'male':
    bankAcc = int(input("Enter amount: "))
    if bankAcc >= 250000:
        print("Подходящ кандидат")
    else:
        print("Неподходящ кандидат")
elif gender == 'female':
    obikolka = int(input("Enter size: "))
    if obikolka >=100:
        print("Подходящ кандидат")
    elif obikolka<0:
        print("Invalid input")
    else:
        print("Неподходящ кандидат")
else:
    print("Invalid input")
