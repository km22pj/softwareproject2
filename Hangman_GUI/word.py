import random

class Word:

    def __init__(self, filename):

        f = open(filename, 'r')
        lines = f.readlines()
        f.close()

        # self.lenlist = []
        self.words = []
        self.count = 0

        for line in lines:
            word = line.rstrip()
            # self.lenlist.append(len(word)) # 각 단어의 길이를 저장함
            self.words.append(word) # words 리스트에 단어를 저장함
            self.count += 1 # 저장된 단어의 개수

        print('%d words in DB' % self.count)

    def test(self):
        return 'default'

    def randFromDB(self, minlength):

        r = random.randrange(self.count) # 저장된 단어 개수 사이에 랜덤으로 숫자 지정

        self.max = 0 #max값 설정
        for i in range(len(self.words)): #단어 길이 만큼 반복
            if len(self.words[i]) > self.max:
                self.max = len(self.words[i]) # 단어 길이가 max보다 크면 max값 수정 max = 20

        if minlength <= self.max:

            self.max = minlength
            # self.min = max # minlength값 저장
            # self.max = max # 단어길이의 최댓값으로 설정


        selected = False

        while not selected:

            if self.max > len(self.words[r]):
                r = random.randrange(self.count)
            else:
                return self.words[r]

