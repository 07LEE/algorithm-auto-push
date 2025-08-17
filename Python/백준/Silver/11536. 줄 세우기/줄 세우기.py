n = int(input())
namelist = []
for _ in range(n):
    namelist.append(input())
if namelist == sorted(namelist, reverse= True):
    print('DECREASING')
elif namelist == sorted(namelist):
    print('INCREASING')
else:
    print('NEITHER')