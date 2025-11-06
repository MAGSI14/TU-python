def Rezultatno(spisuk1, spisuk2):
    proizvedenie = 0
    if len(spisuk1) == len(spisuk2):
        for i in range(len(spisuk1)):
            proizvedenie+=int(spisuk1[i])*int(spisuk2[i])
    elif len(spisuk1) > len(spisuk2):
        razlika = len(spisuk1) - len(spisuk2)
        for i in range(razlika):
            spisuk2.append(spisuk2[i])
        for i in range(len(spisuk2)):
            proizvedenie+=int(spisuk1[i])*int(spisuk2[i])
    elif len(spisuk1) < len(spisuk2):
        razlika = len(spisuk2) - len(spisuk1)
        for i in range(razlika):
            spisuk1.append(spisuk1[i])
        for i in range(len(spisuk1)):
            proizvedenie+=int(spisuk1[i])*int(spisuk2[i])
    print(f'Proizvedenieto na chislata 2 po 2 e {proizvedenie}')
spisuk1 = input('Enter values for 1: ').split(' ')
spisuk2 = input('Enter values for 2: ').split(' ')
Rezultatno(spisuk1, spisuk2)