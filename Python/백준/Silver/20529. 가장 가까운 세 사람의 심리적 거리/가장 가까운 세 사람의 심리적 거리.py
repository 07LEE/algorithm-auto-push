from itertools import combinations

def mbti_to_bit(mbti):
    bit = 0
    for ch in mbti:
        bit <<= 1
        if ch in ('I', 'N', 'F', 'P'):
            bit |= 1
    return bit

T = int(input())
for _ in range(T):
    N = int(input())
    students = input().split()
    
    if N > 32:
        print(0)
        continue
        
    bits = [mbti_to_bit(m) for m in students]
    ans = 12
    
    for a, b, c in combinations(bits, 3):
        dist = (a ^ b).bit_count() + (b ^ c).bit_count() + (a ^ c).bit_count()
        if dist < ans:
            ans = dist
            if ans == 0:
                break
                
    print(ans)