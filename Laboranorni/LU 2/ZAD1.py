n = int(input())
if n<=0:
    print('Incorrect input')
    n = int(input())
max_number = 0
for i in range(1, n+1):
    number = input(f'Enter {i} number: ')
    if i ==1:
        max_number = number
    if number> max_number:
        max_number = number
print(max_number)
