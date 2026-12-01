def solution(n, m, section):
    count = 0
    end = 0

    for num in section:
        if num > end:
            count += 1
            end = num + m - 1

    return count