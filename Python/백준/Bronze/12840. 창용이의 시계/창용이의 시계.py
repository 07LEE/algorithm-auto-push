h, m, s = map(int, input().split())
time = s + m*60 + h*3600
q = int(input())

for _ in range(q):
    l = list(map(int, input().split()))
    if time < 0:
        time += 86400
    time = time % 86400
    if l[0] == 3:
        print(f'{time//3600} {(time%3600)//60} {time%60}')
    elif l[0] == 1:
        time += l[1]
    elif l[0] == 2:
        time -= l[1]