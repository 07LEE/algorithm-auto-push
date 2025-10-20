import math
n = int(input())
ans = 0
for i in range(1, math.floor(n**(1/2))+1):
    ans += (n//i + 1 - i)
print(ans)