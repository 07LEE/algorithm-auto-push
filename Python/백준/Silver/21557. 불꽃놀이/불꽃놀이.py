n = int(input())
a = list(map(int, input().split()))
for i in range(len(a) - 3):
    if a[0] >= a[-1]:
        a[0] = a[0] - 1
    else:
        a[-1] = a[-1] - 1
print(max(a[0], a[-1])-1)