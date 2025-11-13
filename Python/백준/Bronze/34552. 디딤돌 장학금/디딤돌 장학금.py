a = 0
m = list(map(float , input().split()))
n = int(input())
for _ in range(n):
    b, l, s = map(float, input().split())
    if s >= 17 and l >= 2.0:
        a += m[int(b)]
print(int(a))