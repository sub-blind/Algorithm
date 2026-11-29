def solution(myString, pat):
    new_str = ''

    for char in myString:
        if char == 'A':
            new_str += 'B'
        else:
            new_str += 'A'

    if pat in new_str:
        return 1
    else:
        return 0