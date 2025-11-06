import random
list1 = []
n = 0
try:
    n = int(input('Enter n: '))
    if n<20 or n>80:
        raise ValueError
except Exception:
    print('Enter appropriate input!')
else:
    for i in range(n):
        rnd = random.randint(-800, 1000)
        list1.append(rnd)

    count3s = 0      #broi na chislata sus stotici delqshti se na 3
    for i in list1:
        if i<=-100 or i>= 100:
            s = i//100%10
            if s%3 == 0:
                count3s+=1
    # print(f'broqt na chislata sus stotici delqshti se na 3 e {count3s}')

    maxminus = 0
    minplus = 800
    for i in range(len(list1)):
        if list1[i]<0:
            if list1[i]< maxminus:
                maxminus = list1[i]
        elif list1[i]>0:
            if list1[i] < minplus:
                minplus = list1[i]
    otricatelnoIndex = 0
    polojitelnoIndex = 0
    for i in range(len(list1)):
        if list1[i] == maxminus:
            otricatelnoIndex = i
        elif list1[i] == minplus:
            polojitelnoIndex = i
    # print(f'The index of the biggest negative number -> {maxminus} is {otricatelnoIndex}')
    # print(f'The index of the smallest positive number -> {minplus} is {polojitelnoIndex}')

    list2 = []
    for i in list1:    #kratno na 7 i nechetno
        if i%7 == 0 and i%2!=0:
            list2.append(i)
    # print(list2)

    srednoAritmetichno = 0 #srednoaritmetichno
    count = 0
    for i in range(len(list2)):
        if i%2==0:
            srednoAritmetichno+=list2[i]
            count+=1
        srednoAritmetichno = srednoAritmetichno/count
    # print(f'Srednoaritmetichonoto na chislata e {srednoAritmetichno}') -> raboti samo ajo ima chetni chisla v list2

    for i in list2:       # za otricatelni dvucifreni chisla
        if i < 0 and i>-100:
            print(i)
    
    max = 0  #iztrivane na nai golqmoto otricatelno v list2
    if len(list2)>0:
        for i in list2:
            if i < max:
                max = i
        list2.remove(max)

        