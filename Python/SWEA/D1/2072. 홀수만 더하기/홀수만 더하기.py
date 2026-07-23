n = int(input())
for i in range(1, n + 1):
    ans = 0
    li = list(map(int, input().split()))
    for j in li:
        if j % 2 != 0:
            ans += j
    print(f"#{i} {ans}")