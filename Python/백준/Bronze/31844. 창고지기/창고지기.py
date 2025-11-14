t = input()
r, b, e= 0, 0 ,0
for i in range(10):
    if t[i] == '@':
        r = i
    elif t[i] == '#':
        b = i
    elif t[i] == '!':
        e = i
if e < b < r:
    print(r-e-1)
elif r < b< e:
    print(e-r-1)
else:
    print(-1)