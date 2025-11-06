input = input()
l = list(input)
l1 = set(l)
print(l1)
d = {}
for i in l1:
    d[i] = l.count(i) 

for key in d.keys():
    print(f"{key}, {d[key]}")

for item in d.items():
    print(item)

print(d)


    
    
