def solution(s):
    answer = False
    li = []

    for i in range(len(s)):
        if len(li) != 0:
            if li[-1] == '(' and s[i] == ')':
                li.pop()
                continue
        li.append(s[i])

    if len(li) == 0:
        answer = True
    
    return answer 