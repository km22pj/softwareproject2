import sys
import random
from PyQt5.QtWidgets import *

class Example(QWidget):

    def __init__(self):
        super().__init__()

        self.count = 1
        while self.count < 10:
            self.btn = QPushButton(f'Button{self.count}', self)
            self.btn.resize(self.btn.sizeHint())
            random1 = random.randint(0, 300)
            random2 = random.randint(100, 300)
            self.btn.move(random1, random2)
            self.btn.clicked.connect(self.btnClicked)
            self.btn.show()

            self.count += 1

        self.message = QLabel("Message")
        self.messageout = QLineEdit()
        self.messagelayout = QHBoxLayout()
        self.messagelayout.addWidget(self.message)
        self.messagelayout.addWidget(self.messageout)

        self.Restart = QPushButton("Restart")
        self.Restart.clicked.connect(self.StartGame)
        self.startlayout = QHBoxLayout()
        self.startlayout.addWidget(self.Restart)

        self.vbox = QVBoxLayout()
        self.vbox.addStretch(1)
        self.vbox.addLayout(self.messagelayout)
        self.vbox.addLayout(self.startlayout)
        self.setLayout(self.vbox)
        self.setGeometry(700, 300, 500, 400)
        self.setWindowTitle('ToolTips')
        self.show()


    def btnClicked(self):

        button = self.sender()
        if self.count == int(button.text()[-1])+1:
            self.messageout.setText("True")
            button.deleteLater()
            self.count -= 1
        else:
            self.messageout.setText("False")

        if self.count == 1:
            return self.messageout.setText("Success")


    def StartGame(self):

        self.close()
        self.example = Example()


if __name__ == '__main__':

     app = QApplication(sys.argv)
     ex = Example()
     sys.exit(app.exec_())