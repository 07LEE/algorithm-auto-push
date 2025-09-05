q = int(input())
for _ in range(q):
    ta, tb, va, vb = map(int, input().split())
    a = 0
    b = tb * vb
    if ta * va <= b:
        print(b)
    else:
        while a < b:
            a += ta
            va -= 1
        while va != 0:
            if a < b:
                a += ta
                va -= 1
            else:
                b += ta
                va -= 1
        print(max(a, b))