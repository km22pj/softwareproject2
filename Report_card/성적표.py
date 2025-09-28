import pickle
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QWidget, QPushButton, QHBoxLayout, QVBoxLayout, QApplication, QLabel,
                             QComboBox, QTextEdit, QLineEdit)

dbfilename = 'assignment6.dat'


class Example(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.dbfilename = 'assignment6.dat'
        self.scoredb = []
        self.readScoreDB()
        self.showScoreDB()

    def initUI(self):
        self.cb = QComboBox()
        self.cb.addItem("Name")
        self.cb.addItem("Age")
        self.cb.addItem("Score")
        self.cb.move(250, 63)


        self.Name = QLabel("Name: ")
        self.Age = QLabel("Age: ")
        self.Score = QLabel("Score: ")

        self.NameEdit = QLineEdit(self)
        self.AgeEdit = QLineEdit(self)
        self.ScoreEdit = QLineEdit(self)

        hbox1 = QHBoxLayout()
        hbox1.addStretch(1)
        hbox1.addWidget(self.Name)
        hbox1.addWidget(self.NameEdit)
        hbox1.addWidget(self.Age)
        hbox1.addWidget(self.AgeEdit)
        hbox1.addWidget(self.Score)
        hbox1.addWidget(self.ScoreEdit)

        self.Amount = QLabel("Amount: ")
        self.Key = QLabel("Key: ")
        self.AmountEdit = QLineEdit()


        hbox2 = QHBoxLayout()
        hbox2.addStretch(1)
        hbox2.addWidget(self.Amount)
        hbox2.addWidget(self.AmountEdit)
        hbox2.addWidget(self.Key)
        hbox2.addWidget(self.cb)



        self.Add = QPushButton("Add", self)
        self.Del = QPushButton("Del", self)
        self.Find = QPushButton("Find", self)
        self.Inc = QPushButton("Inc", self)
        self.Show = QPushButton("Show", self)

        hbox3 = QHBoxLayout()
        hbox3.addStretch(1)
        hbox3.addWidget(self.Add)
        hbox3.addWidget(self.Del)
        hbox3.addWidget(self.Find)
        hbox3.addWidget(self.Inc)
        hbox3.addWidget(self.Show)


        self.Result = QLabel("Result: ", self)
        hbox4 = QHBoxLayout()
        hbox4.addWidget(self.Result)
        self.ResultEdit = QTextEdit()
        hbox5 = QHBoxLayout()
        hbox5.addWidget(self.ResultEdit)


        vbox = QVBoxLayout()
        vbox.addStretch(1)
        vbox.addLayout(hbox1)
        vbox.addLayout(hbox2)
        vbox.addLayout(hbox3)
        vbox.addLayout(hbox4)
        vbox.addLayout(hbox5)
        self.setLayout(vbox)


        self.Add.clicked.connect(self.Add_)
        self.Del.clicked.connect(self.Del_)
        self.Find.clicked.connect(self.Find_)
        self.Inc.clicked.connect(self.Inc_)
        self.Show.clicked.connect(self.Show_)

        self.setGeometry(400, 200, 500, 300)
        self.setWindowTitle("Assignment6")
        self.show()

    def closeEvent(self, event):
        self.writeScoreDB()

    def readScoreDB(self):
        try:
            fH = open(self.dbfilename, 'rb')
        except FileNotFoundError as e:
            self.scoredb = []
            return

        try:
            self.scoredb = pickle.load(fH)
        except:
            pass
        else:
            pass
        fH.close()

    # write the data into person db
    def writeScoreDB(self):
        fH = open(self.dbfilename, 'wb')
        pickle.dump(self.scoredb, fH)
        fH.close()

    def addScoreDB(self, scdb, name, age, score):
        record = {'Name': name, 'Age': age, 'Score': score}
        scdb += [record]

    def showScoreDB(self):
        self.ResultEdit.clear()  # 결과값 지워줌
        keyname = self.cb.currentText()
        for p in sorted(self.scoredb, key=lambda person: person[keyname]):
            temp = ""
            for attr in sorted(p):
                temp += (attr + "=" + str(p[attr]) + " ")
            self.ResultEdit.append(temp)

    def FindScoreDB(self, keyname, name):
        self.ResultEdit.clear()
        keyname = self.combo.currentText()
        for p in sorted(self.scoredb, key=lambda person: person[keyname]):
            temp2 = ""
            if p['Name'] == name:
                temp2 += ("Age=" + str(p['Age']) + " " + "Name=" + str(p['Name']) + " " + "Score=" + str(p['Score']))
            self.ResultEdit.append(temp2)

    def IncScoreDB(self, scdb, name, amount):
        for p in scdb:
            if p['Name'] == name:
                a = int(p['Score'])
                a += int(amount)
                p['Score'] = str(a)

    def Add_(self):
        if self.NameEdit and self.AgeEdit and self.ScoreEdit:
            self.addScoreDB(self.scoredb, self.NameEdit.text(), self.AgeEdit.text(), self.ScoreEdit.text())
            self.NameEdit.clear()
            self.AgeEdit.clear()
            self.ScoreEdit.clear()

    def Del_(self):
        self.Result_text.clear()
        Name = self.Name_line.text()
        Name = Name.strip()
        Name = ' '.join(Name.split())
        scoredb2 = []
        for p in self.scoredb:
            if p['Name'] != Name:
                scoredb2.append(p)
        self.scoredb = scoredb2
        self.showScoreDB()

    def Find_(self, keyname, name):
        self.Result_text.clear()
        keyname = self.combo.currentText()
        for p in sorted(self.scredb, key=lambda person: person[keyname]):
            temp = ""
            for attr in sorted(p):
                temp += (attr + "=" + str(p[attr]) + " ")
            self.ResultEdit.append(temp)

    def Inc_(self):
        if self.NameEdit and self.AmountEdit:
            self.IncScoreDB(self.scoredb, self.NameEdit.text(), self.AmountEdit.text())
            self.NameEdit.clear()
            self.AmountEdit.clear()

    def Show_(self):
        self.ResultEdit.clear()
        keyname = self.combo.currentText()
        for p in sorted(self.scoredb, key=lambda person: person[keyname]):
            temp = ""
            for attr in sorted(p):
                temp += (attr + "=" + str(p[attr]) + " ")
            self.ResultEdit.append(temp)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = Example()
    sys.exit(app.exec_())