def solution(s):
    result = 0
    for c in s:
        if c == '(':
            result += 1
        else:
            result -= 1
        if result < 0:
            return False
    if result == 0:
        return True
    else:
        return False