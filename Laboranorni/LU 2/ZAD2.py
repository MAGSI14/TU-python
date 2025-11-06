n = int(input())
if n<=0:
    print('Incorrect input')
    n = int(input())
sum = 0
proizvedenie = 1
for i in range(1, n+1):
    number = int(input())
    if number%2 == 0:
        sum+=number
    else:
        proizvedenie*=number
print(f'The sum of the evens = {sum}')
print(f'Proizvedenieto na nechetnite = {proizvedenie}')