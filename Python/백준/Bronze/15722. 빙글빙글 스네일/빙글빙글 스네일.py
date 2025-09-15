n = int(input())
max_y = 1
max_x = 1
min_y = -1
min_x = -1
xy = 0
ans = [0, 0]

for i in range(n):
    if xy % 4 == 0 and ans[-1] != max_y:
        ans[-1] += 1
        if ans[-1] == max_y:
            xy += 1
            max_y += 1
    elif xy % 4 == 1 and ans[0] != max_x:
        ans[0] += 1
        if ans[0] == max_x:
            xy += 1
            max_x += 1
    elif xy % 4 == 2 and ans[-1] != min_y:
        ans[-1] -= 1
        if ans[-1] == min_y:
            xy += 1
            min_y -= 1
    elif xy % 4 == 3 and ans[0] != min_x:
        ans[0] -= 1
        if ans[0] == min_x:
            xy += 1
            min_x -= 1
print(*ans)