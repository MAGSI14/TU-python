number = int(input())
n1 = number%10
number//=10
n2 = number%10
number//=10
n3 = number%10
number//=10
n4 = number%10
number//=10
n5 = number
ns = n1*n2*n3*n4*n5
print(ns)