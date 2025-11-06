n = 0
inital_list = []
try:
    n = int(input())
    if n > 35 or n < 15:
        raise ValueError
except TypeError:
        print('Error')
else:
    for i in range(n):
        number = int(input())
        while number<30 or number>300:
            number = int(input())   
        inital_list.append(number)

count3s = 0
for i in inital_list:
    des = i%100//10
    if des%3==0:
        count3s +=1

min_el = 301
for i in inital_list:
    if i%6==4 and i<min_el:
        min_el = i
if min_el<=300:
    index = inital_list.index(min_el)

second_list = []
for i in inital_list:
    if i<100:
        if i%2==0 or i%3== 0:
            second_list.append(i)

sbor = 0
countI = 0
sredno_aritmetichno = 0
for i in range(len(second_list)):
    if i%2==1:
        sbor +=second_list[i]
        countI+=1
sredno_aritmetichno = sbor/countI

min_chetno = 100
for i in second_list:
    if i%2 == 0 and i<min_chetno:
        min_chetno = i
second_list.remove(min_chetno)

max_nechetno = 30
min_nechetno = 100
for i in second_list:
    if i> max_nechetno:
        if i%2==1:
            max_nechetno = i
    if i<min_nechetno:
        if i%2==1:
            min_nechetno = i
proizv = max_nechetno*min_nechetno
second_list.insert(0, proizv)

