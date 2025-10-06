N, m, M, T, R = map(int, input().split())
ans = 0
x = m
if m + T > M:
    print(-1)
else:
    while N > 0:
        if (x+T) <= M:
            x += T
            N -= 1
        else:
            if (x-R) < m:
                x = m
            else:
                x -= R
        ans += 1
    print(ans)