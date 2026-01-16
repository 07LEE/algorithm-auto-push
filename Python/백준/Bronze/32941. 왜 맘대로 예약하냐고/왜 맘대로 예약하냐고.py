t, x = map(int, input().split())
n = int(input())
ans = 'YES'
for _ in range(n):
    k = int(input())
    a = list(map(int, input().split()))
    if x not in a:
        ans = 'NO'
        break
print(ans)