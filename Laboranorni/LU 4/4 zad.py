input = input()
l = len(input.split())
splitedWords = input.split()
print(splitedWords)
for i in range(l):
    print(splitedWords[i]*l, end = " ")
