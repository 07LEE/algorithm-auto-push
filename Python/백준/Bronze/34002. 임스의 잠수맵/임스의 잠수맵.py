a, b, c = map(int, input().split())
s, v = map(int, input().split())
l = int(input())
L = (250 - l) * 100
time = 0

while v > 0 and L > 0:
    if v * c * 30 < L:
        L -= v * c * 30
        time += v*30
        v = 0
    else:
        v -= 1
        for _ in range(30):
            time += 1
            L -= c
            if L <= 0:
                break
while s > 0 and L > 0:
    if s * b * 30 < L:
        L -= s * b * 30
        time += s*30
        s = 0
    else:
        s -= 1
        for _ in range(30):
            time += 1
            L -= b
            if L <= 0:
                break

while L > 0:
    time += 1
    L -= a
print(time)