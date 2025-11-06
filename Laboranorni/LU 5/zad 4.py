def check(spisuk, a):
    for i in range(len(spisuk)):
        if int(spisuk[i]) > a:
            spisuk[i] = 0
    return spisuk
spisuk = list(input('Enter values: ').split())
a = int(input('a = '))
final = check(spisuk, a)
print(f'The final list looks like this: {final}')