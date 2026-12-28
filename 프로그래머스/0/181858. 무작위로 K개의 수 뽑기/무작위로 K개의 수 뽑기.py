def solution(arr, k):
    answer = list(dict.fromkeys(arr))[:k]
    return answer + [-1] * (k - len(answer))