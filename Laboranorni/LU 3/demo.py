import random

a = list()
a1 = list('Python')
print(a1)
a.append(5)
a.append(10)
a.append(20)
a[0] = 7
print(a)
for i in a:
    print(i, end=" ")
print()
b = list(k for k in range(1, 21) if k%2!=0)
print(b)
print(a1[1:-1])
print()

s = [[1, 2, 3, 4], ['a', 'b', 'c'], [10, 20]]
print(s[2][1])
print(1 in s[2])

# index, count, min, max
print(a.count(10)) #kolko puti se sreshta elementa
print(a.index(7)) #na kakuv index e elementa
print(min(a))
print(max(a))
a.append(22)
a+=[44, 88]
a.insert(14, 3)
a.pop(0)
print(a)
a.reverse()
print(a)
random.shuffle(a)
print(a)
print(random.choice(a))
a1.sort(key = str.lower)
print(a1)
print()

k = (2,4,6) #korteji
print(k)
tup = tuple([10,20,30]) #tuple -> spisuk kum kortej 
print(tup)
tup1 = tuple('Python')
print(tup1)
tup2 = tuple()
tup3 = (7,5,3,6,1)
tup3.index(1)
tup.count(5)
print()

#rechnik -> suvkupnost ot elementi kato vseki edin el ima 2 stoinosti - key i value
# d = {} or d = dict() -> suzdavane na prazen rechnik
d = dict()
d1 = dict(name = 'Ivan', last_name = 'Petrov')
d2 = dict([('name', 'polina'), ('l_name', 'koleva')])
print(d1)
print(d2)
print(len(d1)) #broi keys
# del maha key i value
#rechnik se obhojda po key (maps.j)
for key in d1.keys():
    print(key)