def checkPerfectNum(number):
    sumDeliteli = 0
    for i in range(1, number - 1):
        if number%i == 0:
            sumDeliteli+=i
    if sumDeliteli == number:
        print('This number is perfect')
    else:
        print('This number is not perfect')
number = int(input('Enter a number: '))
checkPerfectNum(number)