# Mnojestvo - ne dopusa povtoreenie na elementi -> set(list/kortej)
a2 = set('Hello')
for i in a2:
    print(i, end = '')
# A | B -> obedinenie, bez da se povtarqt 
# A & B -> sechenie
# A - B -> razlika na mnojestva; el koito se sudurjat v A, no ne i v B
# A ^ B -> vsichki elementi bez dublirashtite se 
# EL in MNOJESTVO -> dali EL se sudurja v mnojestvo; vrushta true i false
# add(), remove() no ako go nqma el vrushta greshka, discard() no ne vrushta greshka, 
# pop() premahva proizvolen element i go vrushta, clear() izchistva mnojestvoto
a1 = set([2, 4, 6])
a1.add(8)
a1.remove(2)
print(a1)
print(a1.pop())

# Nizove
s = "123"
print(s[0])
a1 = "Hello"
print(a1[:]) #fragment ot poziciq 0 do kraq na niza
print(a1[:-1:]) #izrqzvane na posledniq simvol na niza
print(a1[1::2]) #zapochva ot vtoriq simvol do kraq, stupka 2
print(a1[1::]) #izrqzva purviq simvol ot niza
h = "Hello"
w = "World"
print(h + " " + w)
# repr(OBEKT) -> vrushta nizova reprezentaciq na obekta
# capitalize() -> pravi glavna purvata bukva na niza
# join(POSLEDOVATELNOST) -> preobrazuva posledovatelnost
# lower() -> privejda vs simvoli na niza v dolen registur