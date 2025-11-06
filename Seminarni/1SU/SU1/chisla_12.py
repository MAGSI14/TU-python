# 12 zad
enter = input('Enter number or stop: ')
sumProsti = 0
sumNeprosti = 0
while enter!='stop':
    number = int(enter)
    if number<=0:
        print("Number is negative")
    else:
        for i in range(2, number):
            if number%i == 0 :
                sumNeprosti+=number
                break
        else:
            sumProsti+=number
    enter = input('Enter number or stop: ')
print(f'Sumata na prostite chisla e {sumProsti}')
print(f'Sumata na neprostite chisla e {sumNeprosti}')
    