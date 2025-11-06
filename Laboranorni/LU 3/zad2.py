import random
l = [random.randint(-10, 10) for i in range(1, 11)]
print("The original list is ", l)
l1 = list()
for i in range(len(l) - 1):
    l1.append(l[i])
    l1.append(l[i]+l[i+1])
print(l1)