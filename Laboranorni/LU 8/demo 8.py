# DEMO 8
# TRY CATCH IZKLIUCHITELNI SITUACII

#try:
 #   print(x)
#except:
  #  print('An exeption occured')

#pri else ce vliza v bloka samo ako nqma greshka
try:
    print('hello')
except:
    print('Sth went wrong')
else:
    print('Nth wrong')

#try:
 #   print(x)
#except:
 #   print('Sth went wrong')
#finally:
 #   print('Minava prez tova')

try:
    f = open('demofile.txt')
    f.write('Hello worldie')
except:
    print('Sth went wrong txt')
#finally:
 #   f.close()

# raise -> greshka za tip na promenliva ili stoinostta i/ custom greshka
#x = -1
#if x<0:
 #   raise Exception('sorry, no numbers below zero') 

#x = 'hello'
#if not type(x) is int:
 #   raise TypeError('only integers are allowed')


# rabota s failove i moduli
# kogato import file vseki modul se importva po vednuj
# kogato ima moduli s golemi imena moje da se polzvat psedonimi:
    # naprimer: import IMENAMODUL as m
# sled tova polzvame samo sinonima za da dostupim do modula

from math import pi as p #importira se samo konstantata pi as p ot klasa math

import promenliviVModul
print(promenliviVModul.person1) #importira se moi python file

# funkciq dir -> kato rezultat poluchavamne kakvo se sudurja v modula pod formata na spisuk
#import built-in module math
import math
content = dir(math)
print(content)