def solution(n, w, num):
    answer = 0
    y = (num-1) // w
    
    if y % 2 != 0:
        x = w - 1 - ((num - 1) % w)
    else:
        x = (num - 1) % w
    
    Y = (n - 1)//w
    
    for cur_y in range(y, Y + 1):
        if cur_y % 2 != 0:
            box_num = cur_y * w + (w - 1 - x) + 1
        else:
            box_num = cur_y * w + x + 1
        if box_num <= n:
            answer += 1
    
    return answer