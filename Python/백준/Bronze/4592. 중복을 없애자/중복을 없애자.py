while True:
    num = list(map(int, input().split(' ')))
    ans = []
    if num[0] == 0:
        break
    else:
        for i in num[1:]:
            if len(ans) == 0:
                ans.append(i)
            elif i != ans[-1]:
                ans.append(i)
        print(*ans, '$')