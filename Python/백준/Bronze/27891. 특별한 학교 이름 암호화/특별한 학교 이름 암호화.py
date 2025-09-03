dic = {'northlondo': 'NLCS', 'branksomeh': 'BHA', 'koreainter': 'KIS', 'stjohnsbur': 'SJA'}

w = input()
for i in range(1, 27):
    s = ''
    for char in w:
        if ord(char) + i > 122:
            s += chr(ord(char) + i - 26)
        else:
            s += chr(ord(char) + i)
    if s in dic:
        print(dic[s])
        break