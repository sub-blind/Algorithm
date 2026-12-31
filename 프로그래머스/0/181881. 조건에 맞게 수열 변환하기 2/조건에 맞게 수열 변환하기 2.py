def solution(arr):
    x = 0
    changed = True

    while changed:
        changed = False
        next_arr = []

        for num in arr:
            new_num = num

            if num >= 50:
                if num % 2 == 0:
                    new_num = num // 2

            if num < 50:
                if num % 2 == 1:
                    new_num = num * 2 + 1

            if new_num != num:
                changed = True

            next_arr.append(new_num)

        if changed:
            arr = next_arr
            x += 1

    return x