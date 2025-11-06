#zad 4
with open('C:\\Users\\maria\\py pro\\Uni\\Laboranorni\\LU 9\\Document.bin', 'rb') as f:
    r = f.read()
    f.seek(0)
    text = f.read(4) # purvite 4 bukvi
    print(text.decode('ascii'))