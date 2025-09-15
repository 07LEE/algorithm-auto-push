a, b = map(int, input().split())
n = sum([i for i in range(1, a+1)])
ans = n
for i in range(a+1, b+1):
    n += i
    ans = ans * n
print(ans%14579)