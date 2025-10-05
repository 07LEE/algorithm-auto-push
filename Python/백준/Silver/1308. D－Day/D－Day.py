from datetime import datetime
y, m, d = map(int, input().split())
z, n, e = map(int, input().split())
current_date = datetime(y, m, d)
target_date = datetime(z, n, e)
if y+1000 < z or y+1000 == z and (m, d) <= (n, e):
    print('gg')
else :
    print(f'D-{(target_date - current_date).days}') 