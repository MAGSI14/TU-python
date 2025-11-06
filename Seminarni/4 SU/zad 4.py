def Equivalent(desetichno):
    dvoichno = []
    while desetichno>0:
        dvoichno.append(desetichno%2)
        desetichno//=2
    dvoichno.reverse()
    for i in range(len(dvoichno)):
        print(f'{dvoichno[i]}', end='')
desetichno = int(input('Desetichnoto chislo e: '))
Equivalent(desetichno)

    
    