def solution(name, yearning, photo):
    answer = []
    dic = {}
    
    for i in range(len(name)):
        dic[name[i]] = int(yearning[i])
    
    for p in photo:
        n = 0
        for i in p:
            n += dic.get(i, 0)
        answer.append(n)    

    return answer