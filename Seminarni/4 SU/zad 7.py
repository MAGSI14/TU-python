def Func(text, *numbers):
    list = []
    for i in numbers:
        if i <= len(text):
            list.append(text[i])
        else:
            return f'There is no such letter on this index {i}'
    return ''.join(list)
numbers = (5,1,3,5,7,6)
text = 'Hello world!'
print(Func(text , *numbers))