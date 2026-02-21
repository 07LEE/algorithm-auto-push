n = int(input())
d = {"STRAWBERRY": 0, "BANANA": 0, "LIME": 0, "PLUM": 0}
for _ in range(n):
    s, x = input().split()
    d[s] += int(x)
if 5 in d.values():
    print("YES")
else:
    print("NO")