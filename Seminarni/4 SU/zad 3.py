def Equivalent(dvoichno):
    size = 0
    dv = dvoichno
    while dvoichno != 0:
        size+=1
        dvoichno//=10
    desetichno = 0
    for i in range(size):
        if dv%10 !=0:
            desetichno += 2**i
        dv//=10
    print(desetichno)
dvoichno = int(input('Dvoichnoto chislo e: '))
Equivalent(dvoichno)

