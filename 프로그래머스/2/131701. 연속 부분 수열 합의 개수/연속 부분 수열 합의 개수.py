def solution(elements):
    n = len(elements)
    el = elements * 2
    sums = set()
    
    for start in range(n):
        cursum = 0
        for length in range(n):
            cursum += el[start + length]
            sums.add(cursum)
            
    return len(sums)