sentence = input('Enter text: ')
words = sentence.split()
shortest = min(words, key = len)
longest = max(words, key = len)
words.remove(shortest)
words.remove(longest)
text = words[0]
for i in range(1, len(words)):
    text = text +' '+ words[i]
print(text)
