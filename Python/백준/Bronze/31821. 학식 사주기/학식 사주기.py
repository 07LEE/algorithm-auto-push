n = int(input())
a = [0]
ans = 0
for _ in range(n):
    a.append(int(input()))
m = int(input())
for _ in range(m):
    ans += a[int(input())]
print(ans)