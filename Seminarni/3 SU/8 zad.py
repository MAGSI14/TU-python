#8 zad
import random
size = int(input('Enter size of the matrix: '))
matrix = list()
complexList = []
for i in range(size*size):
    matrix.append(random.randint(1, 101))
    if len(matrix)%size == 0:
        complexList.append(matrix.copy())
        matrix.clear()
print(complexList)