# probno na list 1
import random
list1 = []
n = 0
try:
    n = int(input())
    if n<20 or n>30:
        raise ValueError
except Exception:
    print(Exception)
for i in range (n):
    random_n = random.randint(-100, 100)
    list1.append(random_n)
sum_el = 0
for i in range(len(list1)):
    if i%2 == 1:
        sum_el+=list1[i]
count2s = 0
for i in list1:
    if i%2 == 0:
        count2s +=1
proizvedenie_otricatelni = 1
for i in list1:
    if i<0 and i%2%10 == 0:
        proizvedenie_otricatelni *= i
list2 = []
for i in list1:
    if i>n:
        list2.append(i)
max_el = n
min_el = 100
for i in list2:
    if max_el < i:
        max_el = i
    if min_el > i:
        min_el = i
razlika = max_el - min_el
count_nechetni = 0
for i in list2:
    if i%2==1:
        count_nechetni+=1
        print(i)
print(count_nechetni)
list2.remove(min_el)



# probno na list2
n = 0
list1 = []
try:
    n = int(input())
    if n<15 or n>35:
        raise ValueError
except Exception:
    print(Exception)
else:
    for i in range(n):
        number = int(input())
        while number<30 or number>300:
            number = int(input())
        list1.append(number)
    count3s = 0
    for i in list1:
        if (i%100//10)%3==0:
            count3s+=1
    min_el = 300
    for i in list1:
        if i<min_el:
            if i%6==4:
                min_el = i
    list2 = []
    for i in list1:
        if i%2==0 or i%3==0:
            if i<100:
                list2.append(i)
    srednoaritmetichno = 0
    sum_el = 0
    count_el = 0
    for i in range(len(list2)):
        if i%2==1:
            sum_el+=list2[i]
            count_el+=1
    if sum_el>0:
        srednoaritmetichno = sum_el/count_el
    min_chetno = 99
    for i in list2:
        if i%2 == 0 and i<min_chetno:
            min_chetno = i
    list2.remove(min_chetno)