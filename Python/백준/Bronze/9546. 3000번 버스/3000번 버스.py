t = int(input())
for _ in range(t):
    ans = 1
    k = int(input())
    if k != 1:
        for _ in range(k-1):
            ans = (ans + 0.5) *2
    print(int(ans))