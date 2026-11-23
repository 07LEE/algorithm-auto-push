n = int(input())
a = list(map(int, input().split()))
x, y = map(int, input().split())

b = a.copy()
b[x:y+1] = a[x:y+1][::-1]

print(*b)
print(*sorted(b, reverse=1))