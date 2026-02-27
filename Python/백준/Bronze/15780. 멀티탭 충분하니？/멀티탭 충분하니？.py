import math

n, k = map(int, input().split())
a = list(map(int, input().split()))
a = list(map(lambda x: math.ceil(x / 2), a))
print("YES" if n <= k or sum(a) >= n else "NO")