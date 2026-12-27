import re

def solution(myStr):
    split_list = re.split(r"[abc]", myStr)
    answer = []
    
    for s in split_list:
        if s != "":
            answer.append(s)
            
    if len(answer) == 0:
        return ["EMPTY"]
    else:
        return answer