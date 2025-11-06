# 3 * kratni na 2 ili na 5; izvejda spisuk s chetni i posle nechetni
a = list()
for i in range(1, 101):
    if i%2 == 0 or i%5 == 0:
        a.append(i)
a.reverse()
for i in a:
    print(i, end=" ")
print()
chetni = list()
nechetni = list()
for i in a:
    if i%2 == 0:
        chetni.append(i)
    else:
        nechetni.append(i)
for i in chetni:
    print(i, end = ' ')
print()
for i in nechetni:
    print(i, end = ' ')