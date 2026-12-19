def solution(arr, n):
    start = 0 if len(arr) % 2 == 1 else 1
    answer = arr[:]
    for i in range(start, len(arr), 2):
        answer[i] += n
    return answer