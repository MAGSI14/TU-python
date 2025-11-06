#zad 6
import random
numbers = list()
count = int(input('Enter count: '))
for i in range(1, count+1):
    numbers.append(random.randint(1, 101))
vuzhodqsht = list()
nizhodqsht = list()
for i in range(count):
    if i%2==0:
        vuzhodqsht.append(numbers[i])
    else:
        nizhodqsht.append(numbers[i])
vuzhodqsht.sort()
nizhodqsht.sort(reverse=True)
print(f'Vuzhodqsht red: {vuzhodqsht}')
print(f'Nizhodqsht red: {nizhodqsht}')
