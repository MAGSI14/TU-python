# METODI/FUNKCII
# def IME (PARAMETRI):
    #DEFINICIQ/KAKVO DA PRAVI FUNKCIQTA def
def f():
    s = 'Inside f()'
    print(s)
f()

def g(qty, item, price):
    print(f'{qty} {item} cost {price}')
g(4,'bananas', 1.54) # 1 nachin za podavane na parametri
g(qty=5, item = 'bananas', price = 1.77) # podavane na parametri pio keyword i value NO keyword trqbva da se kazva po sushtiq nachin kato parameturut

def k(qty=6, item='apples', price=1.74):
    print(f'{qty} {item} cost {price}')
k(4, 'bananas', 10)
k(220, 'cherries')


#RETURN STATEMENT
# Ako iskame funkciqta da e void izpolzvame return(*vrushta samo stoinost)
def o(): #NE MNOGO DOBUR PRIMER
    print('Hello ')
    print('world')
    return 
o()

def suma(a,b):
    return a+b
d = suma(3,5)
print(d) 

#FUNKCII S PROMENLIV BROI ARGUMENTI
def pr(*argumenti):  #* oznachava che shte ima promenliv broi argumenti(list, kortej)
    result = 0
    for i in argumenti:
        result+=i
    return result
s = pr(1,2,3,4)
print(s)

#LAMBDA STATEMENTS
num = 10
L = lambda n: 2*n+1
print('nechetni: ')
for a in range(num):
    print(L(a), end = ' ')
print('\n kvadrati: ')
for a in range(num):
    print((lambda x: x*x)(a+1), end = ' ')
print()
    #     (lambda izraz) moje da bude zapisan po toq nachin; ako ne podadem a+1 zapochva ot a, prinadlejashto na for, koeto a = 0

#GLOBALNI I LOKALNI PROMENLIVI
def func():
    global var1
    var1 = 10
var1 = 5
print(var1)
func()
print(var1)