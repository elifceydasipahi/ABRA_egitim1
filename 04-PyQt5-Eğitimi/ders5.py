import sys
from PyQt5.QtGui import *
from PyQt5.QtCore import pyqtSlot
from PyQt5.QtWidgets import QMainWindow, QApplication, QWidget, QAction, QPushButton, QWidgetAction

class App(QMainWindow):
    def __init__(self):
        super().__init__()

        self.baslik = "hello"
        self.sol = 10
        self.ust = 10
        self.en = 640
        self.boy = 400

        self.arayuz()

    def arayuz(self):
        self.setWindowTitle(self.baslik)
        self.setGeometry(self.sol, self.ust, self.en, self.boy)

        anaMenu = self.menuBar()
        fileMenu = anaMenu.addMenu('File')
        editMenu = anaMenu.addMenu('Edit')
        viewMenu = anaMenu.addMenu('View')
        newProject = fileMenu.addMenu('New')
        tiklamaButon = QAction('tikla', self)
        newProject.addAction(tiklamaButon)
        tiklamaButon.triggered.connect(self.tiklandi)

        cikisButon = QAction(QIcon('bug.png'), 'Cikis', self)
        cikisButon.setShortcut('Ctrl+C')
        cikisButon.setStatusTip('Uygulamayi Kapat')
        cikisButon.triggered.connect(self.close)
        fileMenu.addAction(cikisButon)

        self.show()

    def tiklandi(self):
        print("tiklandi")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = App()
    window.show()
    sys.exit(app.exec_())