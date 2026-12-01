import sys
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *

def window():
    app = QApplication(sys.argv)
    ekran = QDialog()

    # Buton 1 Düzenlemesi
    b1 = QPushButton(ekran)
    b1.setText("Baslat")
    b1.move(20, 20)
    b1.clicked.connect(b1_tiklandi)

    # Buton 2 Düzenlemesi
    b2 = QPushButton(ekran)
    b2.setText("Durdur")
    b2.move(120, 20)
    b2.clicked.connect(b2_tiklandi)

    # Ekran Düzenlemesi
    ekran.setGeometry(100, 100, 200, 50)
    ekran.setWindowTitle("Koddunyam.net!")
    ekran.show()
    sys.exit(app.exec_())


def b1_tiklandi():
    print("Birinci buton Baslat'a tikladik")


def b2_tiklandi():
    print("Ikinci buton Durdur'a tiklandi")


if __name__ == "__main__":
    window()