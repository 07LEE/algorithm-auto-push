a, b = 10000, 10000

n, m = map(int, input().split())
for _ in range(m):
    c, d = map(int, input().split())
    a = min(a, c)
    b = min(b, d)
ans = min((n//6+1)*a, b*n, (n//6)*a+(n%6)*b) 
print(ans)