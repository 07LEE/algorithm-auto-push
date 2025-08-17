answer = []
c = [0, 0]
num = int(input())
a = input()

answer.append(c[:])
for i in range(num):
    if a[i] == 'E':
        c[0] += 1
    elif a[i] == 'W':
        c[0] -= 1
    elif a[i] == 'S':
        c[1] -= 1
    elif a[i] == 'N':
        c[1] += 1
    answer.append(c[:])

b = set(tuple(i) for i in answer)
print(len(b))