import random

#data = [random.randint(-10, 10) for i in range(20)]
#print(data)
#data = []
#for i in range(20):
#   data.append(random.randint(-10, 10))
#print(data)

#data.sort() # vuzhodqsht red
#print(data)
#data.sort(reverse=True) # nizhodqsht red; reverse=True podrezhda spisuka 
#print(data)
#data.reverse() # reverse obrushta reda na spisuka
#print(data)

#negdata = [x for x in data if x<0]
#print(negdata)
#print(sum(negdata))
#print(sorted(negdata)) #sorted vrushta samo rezultat i ne proomenq spusika
#print(sorted(negdata, reverse=True))
#print(min([x for x in data if x>0 and x%2==0]))
#positiveData = [x for x in data if x%2!=0]
#print(positiveData)
#maxOdd = max([x for x in data if x%2!=0])
#print(maxOdd)
#print(positiveData.count(maxOdd))
#print(positiveData.index(maxOdd))
#print(data.index(maxOdd))

#print(-3%2) = 1

#for i in range(len(data)-1, -1, -1):
 #   if data[i] < 0 and data[i]%2!=0:
  #      data.insert(i+1, data[i]+1)
#print(data)

#matrici
#matrix = [[1, 2, 3], [4, 5, 6]]
#print(matrix)
#print(list(zip(*matrix))) 

#matrix = [[random.randint(1,10) for j in range(3)] for i in range(2)]
#print(matrix)
#print([[row[i] for row in matrix] for i in range(3)])

year = int(input('Year: '))
#print(set(str(year))) #set ne dopuska povtorenie na elementite v spisuk; set e konstuktor na mnojestvo
while True:
    if len(list(str(year))) == len (set(str(year))):  # spisuk ot elementi vuzmojno ovtarqshti se
        break
    year+=1
print(year)

