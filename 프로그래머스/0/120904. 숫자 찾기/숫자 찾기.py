def solution(num, k):
    s = str(num)
    target = str(k)
    idx = s.find(target)
    
    if idx == -1:
        return -1
    else:
        return idx + 1