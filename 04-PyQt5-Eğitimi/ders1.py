import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

class window(QWidget):
    def __init__(self, parent=None):
        super(window, self).__init__(parent)

        self.resize(200, 50)
        self.setWindowTitle("PyQt5 Dersleri")

        self.yazi = QLabel(self)
        self.yazi.setText("Koddunyam.net!")

        font = QFont()
        font.setFamily("Arial")
        font.setPointSize(16)

        self.yazi.setFont(font)
        self.yazi.move(50, 20)

def main():
    app = QApplication(sys.argv)
    ekran = window()
    ekran.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()