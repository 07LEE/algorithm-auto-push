x, y, s = input().split()
ans = [
    int(x) + s.count('R') - s.count('L'),
    int(y) + s.count('U') - s.count('D')
]
print(*ans)
