n = int(input())
d = list(map(int, input().split()))

print('YES')
print(d[-1]*11) if d[-1] != 1 else print(111)