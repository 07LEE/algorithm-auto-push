n = [1, 2, 3, 4]

a, b = map(int, input().split())
for i in range(a + b-1):
    n.append(n.pop(0))
c, d = map(int, input().split())
for i in range(c + d-1):
    n.append(n.pop(0))
print(n[0])