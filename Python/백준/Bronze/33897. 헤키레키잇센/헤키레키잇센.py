import sys
input = sys.stdin.readline

n = int(input())
N = list(map(int, input().split()))
a, b, c, d = 0, 1, 0, 0
for i in N:
    if a <= i:
        c += 1
    else:
        if c > d:
            d = c
        b += 1
        c = 1
    a = i
if c > d:
    d = c
print(b, d)