class OnlyNumbers:
    def __init__(self, initialS):
        self.initialS = initialS
        copy = initialS
        for i in copy:
            if i != 1 and i!=2 and i!=3 and i!=4 and i!=5 and i!=6 and i!=7 and i!=8 and i!= 9 and i != 0:
                initialS.remove(i)
    def showNumbers(self):
        for i in initialS:
            print(i, end=' ')
        print()
    def middle(self):
        size = len(initialS)
        sum = 0
        for i in self.initialS:
            sum+=i
        print('Srednata stoinost na chislata ot pisuka e ', sum/size)
initialS = [1, 's', 9, 'k', 8, 'o', 8, 'o']
newInst = OnlyNumbers(initialS)
newInst.showNumbers()
newInst.middle()