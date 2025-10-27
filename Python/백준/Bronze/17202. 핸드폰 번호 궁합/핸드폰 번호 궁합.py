a = str(input())
b = str(input())
while len(a) >= 2:
    c = ''
    d = ''
    if len(a) == len(b):
        for i in range(len(a)):
            c += str((int(a[i]) + int(b[i])))[-1]
        for i in range(len(a)-1):
            d += str(int(b[i]) + int(a[i+1]))[-1]
    else:
        for i in range(len(b)):
            c += str((int(a[i]) + int(b[i])))[-1]
        for i in range(len(b)):
            d += str(int(b[i]) + int(a[i+1]))[-1]
    a = c
    b = d
print(a+b)