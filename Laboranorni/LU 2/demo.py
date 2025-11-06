#for i in range(1, 11):
 #   print(i, end=" ")
#for letter in range(ord('a'), ord('z')+1):
 #   print(chr(letter))
#for letter in range (ord('a'), ord('f')+1):
 #   print(chr(letter), end = ' ')
#print()

#word = "Python"
#for letter in word:
 #   print(letter)
#n = 1

#while n<=10:
   # print(n)
    #n+=1

#n = int(input('Enter number: '))
#sum = 0 
#while True:
 #   sum = sum + n%10
  #  n//=10
   # if not n:
    #    break
#print(sum)

for number in range(1, 20):
    if number==5:
        continue
    elif number==11:
        break
    print(number, end = " ")