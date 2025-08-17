while True:
    a = str(input())
    if a[-1] == '#':
        break
    oe = int(a.count('1')%2)
    if a[-1] == 'e':
        print(a[:-1]+'0') if oe == 0 else print(a[:-1]+'1')
    else:
        print(a[:-1]+'1') if oe == 0 else print(a[:-1]+'0')