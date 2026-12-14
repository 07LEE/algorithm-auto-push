isbn = input()

for i in range(10):
    c = isbn.replace("*", str(i))

    t = 0
    for l in range(13):
        w = 1 if l % 2 == 0 else 3
        t += int(c[l]) * w
        
    if t % 10 == 0:
        print(i)
        break
