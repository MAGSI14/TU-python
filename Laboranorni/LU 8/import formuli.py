import formuli
enter = input("Enter a command: ")
while (enter!='End'):
    enter = input('Enter a command: ')
    if int(enter) == 1:
        a = int(input('enter a: '))
        ha = int(input('enter ha: '))
        print(formuli.triangle(a, ha))
    elif int(enter) == 2:
        a = int(input('enter a: '))
        print(formuli.square(a))
    elif int(enter) == 3:
        a = int(input('enter a: '))
        b = int(input('enter b: '))
        print(formuli.rectangle(a, b))
    elif int(enter) == 4:
        a = int(input('enter a: '))
        h = int(input('enter h: '))
        print(formuli.romb(a, h))
    elif int(enter) == 5:
        a = int(input('enter a: '))
        b = int(input('enter b: '))
        h = int(input('enter h: '))
        print(formuli.triangle(a, b, h))