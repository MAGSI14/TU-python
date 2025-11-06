#zad python -> json
import json
dictionary = {'name' : 'Magdalena',
              'age': 19,
              'phonenumber' : '0882389274'}
json_object1 = json.dumps(dictionary)
with open('dictionary.json', 'w') as file:
    file.write(json_object1)