number = int(input("Enter a number: "))
if number > 1:
    for i in range(2, number):
        if number%i == 0:
            print('Числото не е просто')
            break
    else:
        print('Числото е просто')
elif number<=0:
    print('Числото не е просто')

