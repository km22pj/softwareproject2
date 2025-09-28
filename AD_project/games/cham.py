import sys
from PyQt5 import Qt
from PyQt5.QtWidgets import QToolButton, QApplication, QWidget, QLabel, QGridLayout, QTextEdit, QLineEdit, QDesktopWidget, QSizePolicy
from PyQt5.QtCore import QCoreApplication
from PyQt5.QtCore import Qt

from chamguess import *

commandList = ['Up', 'Down', 'Left', 'Right', 'Front']

class Button(QToolButton):

    def __init__(self, text, callback):
        super().__init__()
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.setText(text)
        self.clicked.connect(callback)

class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.guess = Guess()
    def initUI(self):

        #layout
        mainGrid = QGridLayout()
        messageLayout = QGridLayout()
        commandLayout = QGridLayout()
        opLayout = QGridLayout()
        self.setLayout(mainGrid)

        #Label
        self.comLabel = QLabel("Computer: ")
        self.meLabel = QLabel("Me: ")
        self.resultLabel = QLabel("Result: ")
        self.stageLabel = QLabel("Stage: ")

        #display
        self.comMessage = QTextEdit()
        self.comMessage.setReadOnly(True)
        self.comMessage.setAlignment(Qt.AlignCenter)
        self.comMessage.setFontPointSize(20)

        self.myMessage = QLineEdit()
        self.myMessage.setReadOnly(True)
        self.myMessage.setAlignment(Qt.AlignCenter)

        self.resultMessage = QLineEdit()
        self.resultMessage.setReadOnly(True)
        self.resultMessage.setAlignment(Qt.AlignCenter)

        self.stageMessage = QLineEdit()
        self.stageMessage.setReadOnly(True)
        self.stageMessage.setAlignment(Qt.AlignCenter)

        # commandLayout, opLayout
        commandLayout.addWidget(self.stageLabel, 0, 0)
        commandLayout.addWidget(self.stageMessage, 1, 0)

        r = 2
        c = 0
        for command in commandList:
            button = Button(command, self.commandClicked)
            commandLayout.addWidget(button, r, c)
            r += 1

        self.okButton = Button('Ok', self.okClicked)
        opLayout.addWidget(self.okButton, 0, 1)
        self.startButton = Button('New', self.newClicked)
        opLayout.addWidget(self.startButton, 0, 0)

        # messageLayout
        messageLayout.addWidget(self.comLabel, 0, 0)
        messageLayout.addWidget(self.comMessage, 1, 0)
        messageLayout.addWidget(self.meLabel, 2, 0)
        messageLayout.addWidget(self.myMessage, 3, 0)
        messageLayout.addWidget(self.resultLabel, 4, 0)
        messageLayout.addWidget(self.resultMessage, 5, 0)

        #mainGrid
        mainGrid.addLayout(messageLayout, 0, 0)
        mainGrid.addLayout(opLayout, 1, 0)
        mainGrid.addLayout(commandLayout, 0, 1, 2, 1)
        mainGrid.setColumnStretch(1, 1)
        mainGrid.setColumnStretch(0, 2)

        self.okButton.setDisabled(True)
        self.center()
        self.resize(360, 300)
        self.setWindowTitle('chamchamcham game')
        self.show()

    def center(self):# 윈도우 사이즈 조정및 정가운데에 위치시키는 함수
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

        # start 버튼을 눌렀을 때

    def newClicked(self):# 게임이 시작된 이후 기본 세팅
        self.comMessage.clear()
        self.myMessage.clear()
        self.resultMessage.setText('참참참')
        self.stageMessage.setText('1')
        self.stageNumber = 1


    def commandClicked(self):# 게임 실행 후 사용자 버튼 클릭시
        button = self.sender()
        text = button.text()

        if self.stageMessage.text() == '':
            return self.resultMessage.setText('New 버튼을 클릭해주세요.')

        if self.resultMessage.text() != '참참참':
            return

        self.myMessage.setText(text)

        commander = self.guess.getCommand(self.guess.howMuch(self.stageNumber))

        for command in commander:
            self.comMessage.insertPlainText(f"\t{command}\n")

        gameResult = self.guess.gameCheck(command, text, self.stageNumber)

        if gameResult == 'Great':
            self.stageNumber += 1
            self.resultMessage.setText(gameResult)
        else:
            self.resultMessage.setText(gameResult)
        self.setDisabled()
        # ok 버튼을 눌렀을때

    def okClicked(self):# 참참참 게임을 이기고 다음 스테이지로 넘어갈때 실행되는 함수
        if (self.resultMessage.text() == 'Great'):
            self.stageMessage.setText(str(self.stageNumber))
            self.comMessage.clear()
            self.myMessage.clear()
            self.resultMessage.setText('참참참')
        else:
            return
    def setDisabled(self):
        if self.resultMessage.text() == 'Great':
            self.startButton.setDisabled(True)
            self.okButton.setDisabled(False)
        if self.resultMessage.text() == 'Game Over':
            self.okButton.setDisabled(True)
            self.startButton.setDisabled(False)
        if self.resultMessage.text() == 'Win':
            self.startButton.setDisabled(False)
            self.okButton.setDisabled(True)
if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())