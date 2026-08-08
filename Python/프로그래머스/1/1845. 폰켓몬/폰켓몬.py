def solution(nums):
    num = len(nums)//2
    nums = len(set(nums))
    answer = min(num, nums)
    return answer