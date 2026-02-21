n = int(input())
h = list(map(int, input().split()))
a = 0
b = 0
for i in h:
    if i >= a:
        b += 1
        a = i
    else:
        a = i
print(b)