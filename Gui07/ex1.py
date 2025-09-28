import sys
from PyQt5.QtWidgets import *

app = QApplication(sys.argv)
print(sys.argv)
label = QLabel("Hello PyQt")

la = QPushButton("quit", label)
label.show()
app.exec_()

