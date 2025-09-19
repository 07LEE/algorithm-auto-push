n = int(input())
a = int(input())
ans = 0
for _ in range(n):
    b = int(input())
    ans += min(abs(a-b), 360-abs(a-b))
    a = b
print(ans)