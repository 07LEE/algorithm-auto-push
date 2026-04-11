while True:
    a, b = input().split()
    if a == '0' and b == '0':
        break
    
    C, c = 0, 0
    for i in range(1, max(len(a), len(b)) + 1):
        v1 = int(a[-i]) if i <= len(a) else 0
        v2 = int(b[-i]) if i <= len(b) else 0
        
        if v1 + v2 + c >= 10:
            C += 1
            c = 1
        else:
            c = 0
            
    print(C)