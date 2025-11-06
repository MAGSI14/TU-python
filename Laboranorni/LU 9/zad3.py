text = 'This is good'
with open('C:\\Users\\maria\\py pro\\Uni\\Laboranorni\\LU 9\\Document.bin', 'wb') as file:
    encoded = text.encode('ascii')
    file.write(encoded)

