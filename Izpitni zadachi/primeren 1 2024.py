list10 = []
for i in range(10):
    number = int(input())
    while number < 0:
        number = int(input())
    list10.append(number)

count_nechetni = 0
for i in list10:
    if i%2==1:
        count_nechetni+=1
print(count_nechetni)

srednoaritmetichno = 0
for i in list10:
    srednoaritmetichno+=i
srednoaritmetichno/=len(list10)

list5 = []
list10.sort(reverse=True)
for i in list10:
    if len(list5) == 5:
        break
    if i%2 == 0:
        list5.append(i)

if len(list5) > 0:
    list5.sort(reverse=True)

list5 = [x for index, x in enumerate(list5) if index%2==1]
print(list5)