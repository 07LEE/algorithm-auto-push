n = int(input())
m = list(map(int, input().split()))

a = 0
b = 0
for i in m:
    if i == 0:
        a += 1
    else:
        a -= 1
    b -= a
print(b)