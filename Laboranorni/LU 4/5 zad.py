input = input()
sp = list()
l = len(input)
bukvi = list()
cifri = list()
znaci = list()
for i in range(l):
    if input[i].isdigit():
        cifri.append(input[i])
    elif input[i].isalpha():
        bukvi.append(input[i])
    else:
        znaci.append(input[i])
        
print(bukvi)
print(cifri)
print(znaci)