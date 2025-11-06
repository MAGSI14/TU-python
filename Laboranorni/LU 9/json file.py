import json
dictionary = {'name' : 'kristian',
              'rollno': 56,
              'phonenumber' : '0883677050'}
json_object = json.dumps(dictionary, indent=4) #dumps pishe vuv fail
with open('sample.json', "w") as outfile:
    outfile.write(json_object)
tup1 = [22, 44, 66]
p1 = json.dumps(tup1)
print(p1)
d1 = json.loads(p1)
print(d1)