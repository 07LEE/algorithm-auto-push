t = int(input())
for _ in range(t):
    d = int(input())
    w = 0
    while (w+1) + (w+1)**2 <= d:
        w += 1
    print(w)