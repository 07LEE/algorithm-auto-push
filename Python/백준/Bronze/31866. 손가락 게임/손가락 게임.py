a, b = map(int, input().split())
if a == b :
    print('=')
elif a == 2:
    if b == 0:
        print('<')
    else:
        print('>')
elif a == 5:
    if b == 2:
        print('<')
    else:
        print('>')
elif a == 0:
    if b == 5:
        print('<')
    else:
        print('>')
else:
    if b == 5 or b ==2 or b ==0:
        print('<')
    else:
        print('=')