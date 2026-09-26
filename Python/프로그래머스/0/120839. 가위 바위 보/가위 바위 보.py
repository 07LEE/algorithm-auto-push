def solution(rsp):
    ans = {'2': '0', '0': '5', '5': '2'}
    answer = ''
    for i in range(len(rsp)):
        answer += ans[rsp[i]]
    return answer