def solution(s):
    answer = []
    S = s.split(' ')
    for i in S:
           answer.append(i.capitalize())
    answer = " ".join(answer)
    return answer