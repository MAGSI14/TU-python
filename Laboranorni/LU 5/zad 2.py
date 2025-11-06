def palindrome(a):
    snum = list(str(a))
    revSnum = snum[::-1]
    for i in range(len(snum)-1):
        if(snum[i] == revSnum[i]):
            continue
        else:
            return 0
            break
    else:
       return 1
a = int(input('enter a: '))
print(palindrome(a))
