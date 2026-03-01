a, b, c, m = map(int, input().split())
x = 0
w = 0
if a > m:
    print(0)
else:
    for _ in range(24):
        if x + a <= m:
            x += a
            w += b
        else:
            x -= c
            if x < 0:
                x = 0
    print(w)