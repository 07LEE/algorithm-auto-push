t = int(input())
for _ in range(t):
    k = int(input())
    li = list(map(int, input().split()))
    n = int(input())
    d, e, t = 0, 0, 3600
    for _ in range(n):
        a, b, c = map(int, input().split())
        if a in li:
            time = b * 60 + c
            if time <= 360 and time >= 0:
                e += 1
            if time < t and time > 0:
                d = a
                t = time
    print(d, e)
