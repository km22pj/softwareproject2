import pickle
import sys
from PyQt5.QtWidgets import (QWidget, QPushButton,
    QHBoxLayout, QVBoxLayout, QApplication, QLabel,
    QComboBox, QTextEdit, QLineEdit)
from PyQt5.QtCore import Qt

class ScoreDB(QWidget):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.dbfilename = 'assignment6.dat'
        self.scoredb = []
        self.readScoreDB()
        self.showScoreDB()
        print(self.scoredb)

    def initUI(self):

        h_label = QHBoxLayout()             #hbox1
        h_label.addStretch(1)
        name_label = QLabel("Name: ")
        age_label = QLabel("Age: ")
        score_label = QLabel("Score: ")
        self.name_text = QLineEdit()
        self.age_text = QLineEdit()
        self.score_text = QLineEdit()
        h_label.addWidget(name_label)
        h_label.addWidget(self.name_text)
        h_label.addWidget(age_label)
        h_label.addWidget(self.age_text)
        h_label.addWidget(score_label)
        h_label.addWidget(self.score_text)

        h_label2 = QHBoxLayout()            #hbox 2
        h_label2.addStretch(1)
        amount_label = QLabel("Amount: ")
        self.amount_text = QLineEdit()
        key_label = QLabel("Key: ")
        self.key_combobox = QComboBox()
        self.key_combobox.addItem("Name")
        self.key_combobox.addItem("Age")
        self.key_combobox.addItem("Score")
        h_label2.addWidget(amount_label)
        h_label2.addWidget(self.amount_text)
        h_label2.addWidget(key_label)
        h_label2.addWidget(self.key_combobox)

        h_button = QHBoxLayout()            #hbox3
        h_button.addStretch(1)
        self.Add = QPushButton("Add", self)
        self.Del = QPushButton("Del", self)
        self.Find = QPushButton("Find", self)
        self.Inc = QPushButton("Inc", self)
        self.Show = QPushButton("Show", self)
        h_button.addWidget(self.Add)
        h_button.addWidget(self.Del)
        h_button.addWidget(self.Find)
        h_button.addWidget(self.Inc)
        h_button.addWidget(self.Show)

        h_label3 = QHBoxLayout()            #hbox4
        result = QLabel("Result:")
        h_label3.addWidget(result)

        h_text = QHBoxLayout()              #hbox5
        self.result_text = QTextEdit()
        h_text.addWidget(self.result_text)

        v_label = QVBoxLayout()             #vbox
        v_label.addLayout(h_label)
        v_label.addLayout(h_label2)
        v_label.addLayout(h_button)
        v_label.addLayout(h_label3)
        v_label.addLayout(h_text)

        self.Add.clicked.connect(self.ADD)
        self.Del.clicked.connect(self.DEL)
        self.Find.clicked.connect(self.FIND)
        self.Inc.clicked.connect(self.INC)
        self.Show.clicked.connect(self.showScoreDB)

        self.setLayout(v_label)
        self.setGeometry(300, 300, 500, 300)
        self.setWindowTitle('Assignment6')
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

    def showScoreDB(self):
        self.result_text.clear()
        for person in sorted(self.scoredb, key=lambda p: p[self.key_combobox.currentText()]):
            temp = ""
            for db in sorted(person):
                temp += db + "=" + str(person[db]) + "      "
            self.result_text.append(temp)

    def ADD(self):
        if self.name_text.text() and self.score_text.text() and self.age_text.text():
            try:
                record = [{"Name": self.name_text.text(), "Age": int(self.age_text.text()), "Score": int(self.score_text.text())}]
                self.scoredb += record
            except Exception as e:
                print(e)
        else:
            print("none input")
            pass
        self.showScoreDB()

    def DEL(self):
        for person in self.scoredb:
            if self.name_text.text() == person["Name"]:
                self.scoredb.remove(person)
        self.showScoreDB()

    def FIND(self):
        if self.name_text.text():
            self.result_text.clear()
            for person in self.scoredb:
                if self.name_text.text() == person["Name"]:
                    temp = ""
                    for db in sorted(person):
                        temp += db + "=" + str(person[db]) + "      "
                    self.result_text.append(temp)
        else:
            print("input name")
        self.name_text.clear()

    def INC(self):
        if self.name_text.text() and self.amount_text.text():
            try:
                for person in self.scoredb:
                    if self.name_text.text() == person["Name"]:
                        amount = int(self.amount_text.text())
                        person["Score"] = int(person["Score"])
                        person["Score"] += amount
                self.showScoreDB()
            except Exception as e:
                print(e)
        else:
            print("input name, amount")
        self.name_text.clear()
        self.amount_text.clear()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = ScoreDB()
    sys.exit(app.exec_())