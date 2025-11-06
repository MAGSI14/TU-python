n = 0
try:
    n = int(input('n = '))
    if n<5 or n>30:
        raise ValueError
except Exception:
    print('Enter correct input!')
else:
    list1 = []
    while n>0:
        number = int(input('number: '))
        while  number< 30 or number>300:
            number = int(input('enter correct number: '))
        list1.append(number)
        n-=1
        
# greshka
    count3s = 0
    for i in list1:
        if (i//10)%3 == 0:
            count3s+=1
    print(f'elementite s desetici kratni na 3 sa {count3s}')
    
    minElement = 300
    for i in list1:
        if i%6 == 4 and i< minElement:
            minElement = i
    indexOfMin = list1.index(minElement)
    print(f'index of the min el/6 s ostatuk 4 e {indexOfMin}')

    list2 = []
    for i in list1:
        if i<100 and i%2==0 or i%3==0:
            list2.append(i)
    print(list2)
    
    #greshka
    srednoaritmetichno = 0
    count = 0
    if len(list2) > 0:
        for i in range(len(list2)):
            if i%2 == 1:
                srednoaritmetichno+=list2[i]
                count+=1
        srednoaritmetichno = srednoaritmetichno/count
        print(f'srednoaritmetichnoto e {srednoaritmetichno}')

        minEl2 = 300
        for i in list2:
            if i< minEl2 and i%2 == 0:
                minEl2 = i
        list2.remove(minEl2)
        print(minEl2)

        maxNechetno = 30
        minNechetno = 300
        for i in list2:
            if i > maxNechetno and i%2 == 1:
                maxNechetno = i
            if i<minNechetno and i%2 == 1:
                minNechetno = i
        proizvedenie = maxNechetno * minNechetno
        list2.insert(0, proizvedenie)
        print(list2)
        


