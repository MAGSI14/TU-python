a = int(input('Enter number: '))
b = int(input('Enter number: '))
operation = input('Çhoose operation: ')
if operation == '+':
    print(f'{a} + {b} = {a+b}')
elif operation == '-':
    print(f'{a} - {b} = {a-b}')
elif operation == '*':
    print(f'{a} * {b} = {a*b}')
elif operation == '/':
    if(b!=0):
        print(f'{a} / {b} = {a/b}')
    else:
        print('You cannot divide by 0')
else:
    print('You entered invalid operator')