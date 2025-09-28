from math import factorial as fact

def factorial(numStr):
    try:
        n = int(numStr)
        r = str(fact(n))
    except:
        r = 'Error!'
    return r

def decToBin(numStr):
    try:
        n = int(numStr)
        r = bin(n)[2:]
    except:
        r = 'Error!'
    return r

def binToDec(numStr):
    try:
        n = int(numStr, 2)
        r = str(n)
    except:
        r = 'Error!'
    return r

def decToRoman(numStr):
    try:
        n = int(numStr)
    except:
        return 'Error!'
    
    if n >= 4000:
        return 'Error!'
    
    # numberBreaks = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    letters = {
        1000: 'M', 900: 'CM', 500: 'D', 400: 'CD',
         100: 'C',  90: 'XC',  50: 'L',  40: 'XL',
          10: 'X',   9: 'IX',   5: 'V',   4: 'IV',
           1: 'I'
    }

    result = ''
    for value in sorted(letters.keys(), reverse=True):
        while n >= value:
            result += letters[value]
            n -= value
    
    return result

def romanToDec(numStr):
    try:
        letters = {
            'M': 1000, 'CM': 900, 'D': 500, 'CD': 400,
            'C': 100, 'XC': 90, 'L': 50, 'XL': 40,
            'X': 10, 'IX': 9, 'V': 5, 'IV': 4,
            'I': 1
        }

        answer = 0 #최종적으로 구할 10진수의 값
        list_ = []

        for k in range(len(numStr)): #numStr에 있는 String 값들을 list_ 에 담음
            list_.append(numStr[k])

        while len(list_) > 0: #list_에 담긴 값 개수가 0개가 될 때까지 반복
            if len(list_) > 1 and list_[0]+list_[1] in letters.keys(): #list의 처음에 나오는 2개의 문자를 합친 문자열이 사전 키값에 있는지 확인
                answer += letters[list_[0]+list_[1]] #키값에 해당하는 값을 answer에 더해줌
                del list_[0: 2] #0과 1 인덱스에 해당하는 리스트 값을 지움
            else:
                if list_[0] in letters.keys(): #list_에 담긴 앞의 1개 문자가 사전 키값에 있을 때
                    answer += letters[list_[0]] #키값에 해당하는 값을 answer에 더해줌
                    del list_[0] #첫번째 인덱스에 해당하는 리스트 값을 지움
        return str(answer) #원하는 10진수에 해당하는 값을 반환
    except:
        return 'Error!'

constantdic = {
    'pi': "3.141592",
    '빛의 이동 속도 (m/s)': "3E+8",
    '소리의 이동 속도 (m/s)': "340",
    '태양과의 평균 거리 (km)': "1.5E+8",
}

functiondic = {
    'factorial (!)': factorial,
    '-> binary': decToBin,
    'binary -> dec': binToDec,
    '-> roman': decToRoman,
    'roman -> dec': romanToDec,
}

