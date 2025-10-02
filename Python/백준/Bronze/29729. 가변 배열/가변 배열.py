s, n, m = map(int, input().split())
a = 0
for _ in range(n+m):
    i = int(input())
    a = a + 1 if i == 1 else a - 1
    if a > s:
        s *= 2
print(s)