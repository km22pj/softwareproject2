import random

class Guess:

    def __init__(self):
        self.randomnumber = random.randint(1, 100)
        self.guessedint = set()
        self.numTry = 5

    def guess(self, num):

        try:
            num = int(num) #String 값을 int로 변환함

            if num < 1 or num > 100:  # 범위 밖의 숫자가 적힐 때
                return "input 1 ~ 100"
            if num not in self.guessedint:  # 추측한 숫자 추가
                self.guessedint |= {num}
            else:  # 추측한 숫자가 이미 있다면 리턴
                return "already guessed"

            if self.randomnumber > num:
                return "Up"
            elif self.randomnumber < num:
                return "Down"
            else:
                return "Correct!"

        except ValueError: # ValueError가 발생하면 예외처리, 공백이나 문자가 있을경우
            return "input integer"


    def displayGuessed(self):

        guessed = '' #추측한 숫자 상태를 보여줌
        for c in sorted(list(self.guessedint)): # 정렬해 줌
            guessed += (str(c) + ' ') #int를 str 형으로 바꿔서 문자열에 저장함
        return guessed

    def decrease(self): # 시도 횟수 감소시키는 함수
        self.numTry -= 1

