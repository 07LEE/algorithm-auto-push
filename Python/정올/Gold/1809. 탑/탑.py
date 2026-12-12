n = int(input())
m = list(map(int, input().split()))
ans = [0] * n
s = []

for i, h in enumerate(m):
    while s and m[s[-1]] < h:
      s.pop()
    if s:
      ans[i] = s[-1] + 1
    s.append(i)

print(*ans) 
