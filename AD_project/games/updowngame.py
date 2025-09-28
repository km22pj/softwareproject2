import sys
from updownguess import Guess

from PyQt5.QtWidgets import *

class updowngame(QWidget):

    def __init__(self):
        super().__init__()

        self.number = QLabel("Input number") #입력할 숫자
        self.inputnumber = QLineEdit()
        self.numberlayout = QHBoxLayout()
        self.numberlayout.addWidget(self.number)
        self.numberlayout.addWidget(self.inputnumber)

        self.guessbutton = QPushButton("guess") # 추측 버튼
        self.guessbutton.clicked.connect(self.guessButton)
        self.numberlayout.addWidget(self.guessbutton)

        self.message = QLabel("Message") # 상태 메시지 출력
        self.messageout = QLineEdit()
        self.messageout.setReadOnly(True)
        self.messagelayout = QHBoxLayout()
        self.messagelayout.addWidget(self.message)
        self.messagelayout.addWidget(self.messageout)

        self.guessed = QLabel("Guessed Int") # 추측한 숫자들
        self.guessedint = QLineEdit()
        self.guessedint.setReadOnly(True)
        self.guessedintlayout = QHBoxLayout()
        self.guessedintlayout.addWidget(self.guessed)
        self.guessedintlayout.addWidget(self.guessedint)

        self.startgame = QPushButton("Start game") #게임 시작버튼
        self.startgame.clicked.connect(self.startGame)
        self.startgamelayout = QHBoxLayout()
        self.startgamelayout.addWidget(self.startgame)

        self.life = QLabel("Try left") # 시도할 수 있는 횟수
        self.remaininglives = QLineEdit()
        self.remaininglives.setReadOnly(True)
        self.remainingliveslayout = QHBoxLayout()
        self.remainingliveslayout.addWidget(self.life)
        self.remainingliveslayout.addWidget(self.remaininglives)

        self.vbox = QVBoxLayout()
        self.vbox.addLayout(self.numberlayout)
        self.vbox.addLayout(self.messagelayout)
        self.vbox.addLayout(self.guessedintlayout)
        self.vbox.addLayout(self.remainingliveslayout)
        self.vbox.addLayout(self.startgamelayout)

        self.setLayout(self.vbox)
        self.setGeometry(800, 300, 300, 400)
        self.setWindowTitle("Updown Game")
        self.startGame()
        self.show()

    def startGame(self):

        self.guess = Guess()
        self.remaininglives.setText(str(self.guess.numTry))
        self.inputnumber.clear()
        self.guessedint.clear()
        self.messageout.clear()

    def guessButton(self):

        num = self.inputnumber.text()
        self.messageout.setText(self.guess.guess(num))
        self.guessedint.setText(self.guess.displayGuessed())

        if self.messageout.text() == "Down" or self.messageout.text() == "Up": #추측한 숫자가 틀렸을 때
            self.guess.decrease() # 시도횟수감소
            self.remaininglives.setText(str(self.guess.numTry))

        self.inputnumber.clear()

        if self.messageout == "Correct!":
            self.inputnumber.clear()
            return

        if self.remaininglives.text() == "0": #시도 횟수 다 없어졌을 때
            return self.messageout.setText(f"Fail, answer is %s" % self.guess.randomnumber)


if __name__ == "__main__":

    app = QApplication(sys.argv)
    game = updowngame()
    sys.exit(app.exec_())