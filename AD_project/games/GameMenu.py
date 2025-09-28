import sys

from updowngame import *
from cham import *
from randomclickgame import *

class GameMenu(QWidget):

    def __init__(self):
        super().__init__()

        self.message = QLabel("게임을 선택 하세요")
        self.message.setAlignment(Qt.AlignCenter)
        font = self.message.font()
        font.setPointSize(font.pointSize() + 15)
        self.message.setFont(font)
        self.messagelayout = QHBoxLayout()
        self.messagelayout.addWidget(self.message)

        self.chamgame = QPushButton("Cham game")
        self.updowngame = QPushButton("Updown game")
        self.randomclickgame = QPushButton("Random button click game")
        self.chamgame.clicked.connect(self.buttonClicked)
        self.updowngame.clicked.connect(self.buttonClicked)
        self.randomclickgame.clicked.connect(self.buttonClicked)
        self.gameslayout = QHBoxLayout()
        self.gameslayout.addWidget(self.chamgame)
        self.gameslayout.addWidget(self.updowngame)
        self.gameslayout.addWidget(self.randomclickgame)

        self.vbox = QVBoxLayout()
        self.vbox.addStretch(1)
        self.vbox.addLayout(self.messagelayout)
        self.vbox.addStretch(1)
        self.vbox.addLayout(self.gameslayout)
        self.vbox.addStretch(1)

        self.setLayout(self.vbox)
        self.setGeometry(700, 300, 500, 400)
        self.setWindowTitle("GameMenu")
        self.show()

    def buttonClicked(self):

        button = self.sender()
        key = button.text()

        if key == "Cham game":
            self.cham = MyApp()

        elif key == "Updown game":
            self.updown = updowngame()

        elif key == "Random button click game":
            self.randomclick = Example()


if __name__ == "__main__":

    app = QApplication(sys.argv)
    game = GameMenu()
    sys.exit(app.exec_())