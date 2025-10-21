import sys
input = sys.stdin.readline

n, b, h, w = map(int, input().split())
ans = []
for _ in range(h):
    p = int(input())
    a = list(map(int, input().split()))
    if max(a) >= n and n*p <= b:
        ans.append(n*p)

print(min(ans)) if ans != [] else print('stay home')