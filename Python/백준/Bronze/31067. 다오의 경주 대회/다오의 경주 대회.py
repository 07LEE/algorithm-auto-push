n, k = map(int, input().split())
a = list(map(int, input().split()))
ans = 0
i = a[0]
for j in range(1, n):
    if i < a[j]:
        i = a[j]
        pass
    elif i >= a[j] + k:
        ans = -1
        break
    else:
        ans += 1
        i = a[j] + k
print(ans)