#zad 1 try exception
def read_from_file(name):
    try:
        f = open(name)
        info_file = f.read()
        print(info_file)
    except:
        print('This file does not exist')
    finally:
        f.close()
name = 'my python file'
read_from_file(name)
