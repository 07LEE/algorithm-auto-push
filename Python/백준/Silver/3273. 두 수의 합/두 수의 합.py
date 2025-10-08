n = int(input())
m = sorted(list(map(int, input().split())))
x = int(input())
ans = 0

a, b = 0, n-1
while a < b:
    if m[a] + m[b] == x:
        ans += 1
        a += 1
        b -= 1
    elif m[a] + m[b] > x:
        b -= 1
    else:
        a +=1
print(ans)