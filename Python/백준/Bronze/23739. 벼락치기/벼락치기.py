n = int(input())
a = 0
time = 30
for _ in range(n):
    t = int(input())
    if time*2 >= t:
        a += 1
    if time - t <= 0:
        time = 30
    else:
        time = time - t
print(a)