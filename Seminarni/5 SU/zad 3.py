class Numbers:
    def __init__(self, numbers):
        for i in numbers:
            if type(i) == int:
                numbers.append(i)
        self.numbers = numbers
    def returnSpisuk(self):
        spisuk1 = self.numbers
        spisuk2 = self.numbers
        while len(spisuk1) != len(spisuk2):
            if len(spisuk1) < len(spisuk2):
                spisuk1.append(0)
            elif len(spisuk2) < len(spisuk1):
                spisuk2.append(0)
        finalList = []
        for i in range(spisuk1):
            finalList[i] = spisuk1[i] + spisuk2[i]
        return finalList
spisuk1 = Numbers([1, 2, 5, 7, 0])
spisuk2 = Numbers([2, 8, 5])
result = spisuk1.returnSpisuk(spisuk2)
print(result)
