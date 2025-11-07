n = int(input())
a = [i for i in range(1, n+1)]
while len(a) != 1:
    a = a[1::2]
print(a[0])