class Guess:

    def __init__(self, word):

        self.guessedChars = [] # 추측했던 문자들을 담아 놓기위한 리스트
        self.secretWord = word #랜덤으로 정해진 단어 ex)able
        self.numTries = 0 #시도한 횟수

        self.currentStatuslist = [] #현재 적은 답의 상태 나타내는 리스트 ex['_', '_', '_', '_']
        for i in range(len(self.secretWord)):
            self.currentStatuslist += "_"#최기화값으로 비어있는 칸, 인덱스 값만 채워주기 위한 "_"


    def display(self): #현재 게임 상태를 보여줌

        self.currentStatus = ""# 현재 답 상태를 나타내는 빈 문자열 "____"
        for j in range(len(self.secretWord)):
            self.currentStatus += self.currentStatuslist[j]
        print("Current: " + self.currentStatus + "\n" + "Tries: " + str(self.numTries)) #현재 답 상태와 시도 횟수 출력
        print(self.secretWord)

    def guess(self, character): #ex) a
        if character in self.guessedChars: #이미 추측했던 문자인지 확인
            return False

        else:
            self.guessedChars += character #추측한 문자를 추가함 ex [a]
            if character in self.secretWord: #맞춰야할 단어안에 추측한 문자가 있는지 확인
                for i in range(len(self.secretWord)): #맞춰야할 단어안의 문자 전부를 추측한 문자와 비교함 ex) i = 1
                    if character == self.secretWord[i]:
                        self.currentStatuslist[i] = character #맞춰야할 단어의 인덱스값에 해당하는 currentStatuslist의 "_"값을 추측한 문자로 변환시킴
                        if "_" not in self.currentStatuslist: #"_"값이 없을때, 즉 문자 전부를 맞췄을때 True 반환
                            print("SecretWord: " + self.secretWord)
                            return True
                return False

            else:
                self.numTries += 1 #시도 횟수 증가시킴
                return False


