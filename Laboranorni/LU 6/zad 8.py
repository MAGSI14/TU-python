def Mediana(sorted_numbers):
    size = len(sorted_numbers)
    sreda = size//2
    if size%2 == 1:  
        print('Medianata e %.1f',sorted_numbers[sreda])
    else: 
        print('Medianata e %.1f', (sorted_numbers[sreda-1] + sorted_numbers[sreda])/2)
sorted_numbers = (1,2,5.55,8,9, 11)
Mediana(sorted_numbers)