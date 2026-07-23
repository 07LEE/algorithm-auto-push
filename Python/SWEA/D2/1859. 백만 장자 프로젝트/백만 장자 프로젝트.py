t = int(input())
for T in range(1, t + 1):
    n = int(input())
    p = list(map(int, input().split()))
    mp = 0
    ans = 0
    for pp in reversed(p):
        if pp > mp:
            mp = pp
        else:
            ans += mp - pp
    print(f"#{T} {ans}")