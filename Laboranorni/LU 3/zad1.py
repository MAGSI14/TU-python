#input cqlo chislo; formirame 2 korteja -> 1 e za cifrite na chisloto; 2 e za cifrite v obraten red
n = int(input('Enter a number '))
s = list()
while n>=1:
    s.append(n%10)
    n//=10
tup = tuple(s)
print(tup)
print(tuple(s[::-1]))