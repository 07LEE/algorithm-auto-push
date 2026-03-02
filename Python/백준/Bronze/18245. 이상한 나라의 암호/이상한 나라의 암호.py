n = 1
while True:
    m = 0
    w = input()
    W = ""
    if w == "Was it a cat I saw?":
        break
    else:
        for i in w:
            if m == 0:
                W += i
                m += 1
            elif m == n:
                m = 0
            else:
                m += 1
    print(W)
    n += 1