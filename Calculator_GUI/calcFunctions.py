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
        return "Error!"

    if n >= 4000:
        return "Error!"

    romans = [
        (1000, "M"), (500, "CM"), (100, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"),
        (1, "I")
    ]

    idx = 0
    result = ""

    while n > 0:
        if n >= romans[idx][0]:
            result += romans[idx][1]
            n -= romans[idx][0]

        else:
            idx += 1
    return result



def romanToDec(numStr):
    return 'Roman to Dec'

constantdic = {
    'pi': "3.141592",
    '빛의 이동 속도 (m/s)': "3E+8",
    '소리의 이동 속도 (m/s)': "340",
    '태양과의 평균 거리 (km)': "1.5E+8",
}

functiondic = {
    'factorial (!)':factorial,
    '-> binary' : decToBin,
    'binary -> dec': binToDec,
    '-> roman': decToRoman,
    'roman -> dec': romanToDec,
}
# constanttup = (
#     ('pi', '3.141592'),
#     ('빛의 이동 속도 (m/s)', '3E+8'),
#     ('소리의 이동 속도(m/s)', '340'),
#     ('태양과의 평균 거리(km)', '1.5E+8'),
# )
#
# functiontup = (
#     ('factorial (!)', factorial),
#     ('-> binary', decToBin),
#     ('binary -> dec', binToDec),
#     ('-> roman', decToRoman),
# )