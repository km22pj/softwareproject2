import sys
from PyQt5.QtWidgets import *

class MyWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SWP2")
        self.setGeometry(700, 300, 500, 400)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    my_window = MyWindow()
    my_window.show()
    print(isinstance(my_window, QMainWindow))
    app.exec_()

