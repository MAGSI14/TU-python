def Funct(*argumenti):
    listOfArguments = []
    if not argumenti:
        return 'There are no arguments!'
    else:
        average = sum(argumenti) / len(argumenti)
        listOfArguments.append(average)
        minEl = min(argumenti)
        listOfArguments.append(minEl)
        maxEl = max(argumenti)
        listOfArguments.append(maxEl)
        return listOfArguments    
resultList = Funct(1, 5, 9, 55)
print(resultList)