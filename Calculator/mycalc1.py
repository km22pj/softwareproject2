from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QLineEdit
from PyQt5.QtWidgets import QLayout, QGridLayout


class Calculator(QWidget):

    def __init__(self, parent=None):
        super().__init__(parent)

        # Display Window
        self.display = QLineEdit("0")
        self.display.setReadOnly(True)# 읽기 전용
        self.display.setAlignment(Qt.AlignRight)#우측 정렬, alignment 가지런함
        self.display.setMaxLength(15) #최대 텍스트 길이 제한

        # Layout
        mainLayout = QGridLayout()
        mainLayout.setSizeConstraint(QLayout.SetFixedSize) # 창크기 고정

        mainLayout.addWidget(self.display, 0, 0, 1, 1) #행, 열 번호, 행, 열 길이 + 정렬기능

        self.setLayout(mainLayout) #class calulator
        self.setWindowTitle("My Calculator")
        self.show()

if __name__ == '__main__':

    import sys

    app = QApplication(sys.argv)
    calc = Calculator()
    sys.exit(app.exec_())

