list1 = [1,4,5,3,9,2,6,8,7,9]
list1.sort()
print(list1)
result = [x for x in list1 if x>5]
print(result)
for i in range(10):
    print(f'{list1[i]}, {i}', end=' ')
print()
set_r = set(list1)
print(set_r)
list1.sort(reverse = True)
sorted_list1 = list1
print(sorted_list1)

n = 1234
edinici = n%10
desetici = n//10%10
stotici = n//100%10
hilqdni = n//1000%10
print(edinici)
print(desetici)
print(stotici)
print(hilqdni)

try:
    n1 = int(input())
    if n1%2 == 1:
        raise ValueError('Enter an even number')
except Exception as e:
    print(e)

