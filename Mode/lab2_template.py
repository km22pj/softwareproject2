def solution(lst):
    answer = []
    dic = {}
    for i in lst:
        if i not in dic.keys():
            dic[i] = 1
        else:
            dic[i] += 1

    for key in dic:
        if dic[key] > 1 and dic[key] >= max(dic.values()):
            answer.append(key)

    if len(dic.values()) <= 1:
        return []
    else:
        return answer

print(solution([1, 2, 3, 4, 5, 5])) #[5]
print(solution([12, 17, 19, 17, 23])) #[17]
print(solution([26, 37, 26, 37, 91])) #[26, 37]
print(solution([28, 30, 32, 34, 144])) #[]
print(solution([1, 1, 1, 1, 1, 1, 1, 1])) #[]