#2 4 6 8 10 
#2 zad
M = int(input('M: '))
N = int(input('N: '))
mnojestvo = set()
for i in range(M, N+1):
    if i%12==0:
        continue
    elif i%3==0 or i%4==0:
        mnojestvo.add(i)
print(mnojestvo)