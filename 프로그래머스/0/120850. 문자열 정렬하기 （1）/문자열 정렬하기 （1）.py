def solution(my_string):
    answer = []
    for i in my_string:
        if i.isdigit():
            number = int(i)
            answer.append(number)
    answer.sort()
    return answer