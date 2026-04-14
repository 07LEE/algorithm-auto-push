n = int(input())
w = 0
for _ in range(n):
    s, c, a, r = map(int, input().split())
    if s >= 1000 or c >= 1600 or a >= 1500 or (r <= 30 and r > -1):
        w += 1
print(w)
