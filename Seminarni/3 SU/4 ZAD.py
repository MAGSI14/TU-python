#4 zad
kortej1 = tuple(input('Enter text: '))
distance = int(input('Énter distance: '))
kortej2 = ()
size = len(kortej1)
for i in range(0 ,size, distance):
    kortej2+=tuple(kortej1[i])
print(kortej2)

