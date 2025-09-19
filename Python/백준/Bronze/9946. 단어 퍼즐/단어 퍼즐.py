from collections import Counter

n = 0
while True:
    n += 1
    a = input()
    b = input()
    if a and b == 'END':
        break
    else:
        if Counter(a) == Counter(b):
            ans = 'same'
        else:
            ans = 'different'
        print(f'Case {n}: {ans}')