def calculator(deistvie, a, b):
    if deistvie == '+':
        return a+b
    elif deistvie == '-':
        return a-b
    elif deistvie == '*':
        return a*b
    elif deistvie == '/':
        if b == 0:
            return 'Cannot divide by zero'
        else:
            return a/b
    else:
        return 'Í cannot calculate that'
deistvie = input('Enter a symbol: ')
a = int(input('a = '))
b = int(input('b = '))
result = calculator(deistvie, a, b)
print(f'The result is: {result}')