import sys
import zmq
from pathlib import Path
from client import KutuphaneIstemci
from PyQt5.QtCore import QThread

from PyQt5.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QTabWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QSpinBox,
    QHeaderView,
    QMessageBox,
    QAbstractItemView
)


class IstekThread(QThread):

    def __init__(self, istek):
        super().__init__()
        self.istek = istek
        self.sonuc = None

    def run(self):

        istemci = None

        try:
            istemci = KutuphaneIstemci()
            self.sonuc = istemci.istek_gonder(self.istek)

        except zmq.Again:
            self.sonuc = {
                "basarili": False,
                "mesaj": (
                    "Sunucudan zamanında yanıt alınamadı. "
                    "İşlemi tekrar yapmadan önce sonucu kontrol ediniz."
                )
            }

        except Exception as hata:
            self.sonuc = {
                "basarili": False,
                "mesaj": f"Haberleşme hatası: {hata}"
            }

        finally:
            if istemci is not None:
                istemci.kapat()


class KutuphaneArayuz(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Kütüphane Yönetim Sistemi")
        self.resize(1000, 650)

        self.is_parcacigi = None

        self.sekmeleri_olustur()
        self.kitaplar_sekmesi()
        self.ekleme_sekmesi()
        self.odunc_sekmesi()
        self.iade_sekmesi()

        self.butonlari_bagla()
        self.kitaplari_listele()


    def sekmeleri_olustur(self):

        self.tabWidget = QTabWidget()

        self.tab_kitaplar = QWidget()
        self.tab_ekle = QWidget()
        self.tab_odunc = QWidget()
        self.tab_iade = QWidget()

        self.tabWidget.addTab(self.tab_kitaplar, "Kitaplar")
        self.tabWidget.addTab(self.tab_ekle, "Kitap Ekle")
        self.tabWidget.addTab(self.tab_odunc, "Ödünç Al")
        self.tabWidget.addTab(self.tab_iade, "İade Et")

        self.setCentralWidget(self.tabWidget)


    def form_yerlestir(self, sekme, form, buton):

        layout = QVBoxLayout()

        layout.addLayout(form)
        layout.addWidget(buton)
        layout.addStretch()

        sekme.setLayout(layout)


    def kitaplar_sekmesi(self):

        lbl_arama = QLabel("Kitap veya yazar ara:")

        self.txt_arama = QLineEdit()
        self.txt_arama.setPlaceholderText(
            "Kitap adı veya yazar giriniz..."
        )

        self.btn_ara = QPushButton("Ara")
        self.btn_yenile = QPushButton("Listeyi Yenile")
        
        self.tbl_kitaplar = QTableWidget()
        self.tbl_kitaplar.setAlternatingRowColors(True)
        self.tbl_kitaplar.setColumnCount(5)
        self.tbl_kitaplar.verticalHeader().setFixedWidth(40)

        self.tbl_kitaplar.setHorizontalHeaderLabels([
            "Kitap Adı",
            "Yazar",
            "ISBN",
            "Toplam Adet",
            "Mevcut Adet"
        ])

        self.tbl_kitaplar.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tbl_kitaplar.setEditTriggers(
            QAbstractItemView.NoEditTriggers
        )

        arama_layout = QHBoxLayout()

        arama_layout.addWidget(self.txt_arama)
        arama_layout.addWidget(self.btn_ara)
        arama_layout.addWidget(self.btn_yenile)

        layout = QVBoxLayout()

        layout.addWidget(lbl_arama)
        layout.addLayout(arama_layout)
        layout.addWidget(self.tbl_kitaplar)

        self.tab_kitaplar.setLayout(layout)


    def ekleme_sekmesi(self):

        self.txt_kitap_adi = QLineEdit()
        self.txt_yazar = QLineEdit()
        self.txt_isbn = QLineEdit()

        self.spin_adet = QSpinBox()
        self.spin_adet.setRange(1, 10000)

        self.btn_ekle = QPushButton("Kitap Ekle")

        form = QFormLayout()

        form.addRow("Kitap Adı:", self.txt_kitap_adi)
        form.addRow("Yazar:", self.txt_yazar)
        form.addRow("ISBN:", self.txt_isbn)
        form.addRow("Adet:", self.spin_adet)

        self.form_yerlestir(
            self.tab_ekle, form, self.btn_ekle
        )


    def odunc_sekmesi(self):

        self.txt_odunc_isbn = QLineEdit()
        self.txt_kisi_adi = QLineEdit()

        self.btn_odunc = QPushButton("Ödünç Al")

        form = QFormLayout()

        form.addRow("ISBN:", self.txt_odunc_isbn)
        form.addRow("Kişi Adı:", self.txt_kisi_adi)

        self.form_yerlestir(
            self.tab_odunc, form, self.btn_odunc
        )


    def iade_sekmesi(self):

        self.spin_odunc_id = QSpinBox()
        self.spin_odunc_id.setRange(1, 2147483647)

        self.btn_iade = QPushButton("İade Et")

        form = QFormLayout()

        form.addRow(
            "Ödünç Kayıt Numarası:",
            self.spin_odunc_id
        )

        self.form_yerlestir(
            self.tab_iade, form, self.btn_iade
        )


    def butonlari_bagla(self):

        self.btn_ara.clicked.connect(self.kitap_ara)
        self.btn_yenile.clicked.connect(self.kitaplari_listele)
        self.btn_ekle.clicked.connect(self.kitap_ekle)
        self.btn_odunc.clicked.connect(self.kitap_odunc_al)
        self.btn_iade.clicked.connect(self.kitap_iade_et)

        self.txt_arama.returnPressed.connect(self.kitap_ara)


    def tabloyu_doldur(self, kitaplar):

        anahtarlar = [
            "kitap_adi",
            "yazar",
            "isbn",
            "adet",
            "mevcut_adet"
        ]

        self.tbl_kitaplar.setRowCount(len(kitaplar))

        for satir, kitap in enumerate(kitaplar):

            for sutun, anahtar in enumerate(anahtarlar):

                self.tbl_kitaplar.setItem(
                    satir,
                    sutun,
                    QTableWidgetItem(str(kitap[anahtar]))
                )


    def formu_temizle(self, islem):

        if islem == "ekle":

            self.txt_kitap_adi.clear()
            self.txt_yazar.clear()
            self.txt_isbn.clear()
            self.spin_adet.setValue(1)

        elif islem == "odunc_al":

            self.txt_odunc_isbn.clear()
            self.txt_kisi_adi.clear()


    def istek_gonder(self, istek):

        if self.is_parcacigi is not None:
            return

        self.tabWidget.setEnabled(False)

        self.statusBar().showMessage(
            "İşlem gerçekleştiriliyor..."
        )

        self.is_parcacigi = IstekThread(istek)

        self.is_parcacigi.finished.connect(
            self.istek_tamamlandi
        )

        self.is_parcacigi.start()


    def istek_tamamlandi(self):

        islem = self.is_parcacigi.istek["islem"]
        sonuc = self.is_parcacigi.sonuc

        self.is_parcacigi.deleteLater()
        self.is_parcacigi = None

        self.tabWidget.setEnabled(True)

        if not sonuc["basarili"]:

            QMessageBox.warning(
                self, "Hata", sonuc["mesaj"]
            )

            self.statusBar().showMessage("İşlem başarısız.")
            return

        if islem in ("listele", "ara"):

            self.tabloyu_doldur(sonuc["veri"])

            self.statusBar().showMessage(
                f"{len(sonuc['veri'])} kitap bulundu."
            )

            return

        mesaj = sonuc["mesaj"]

        if islem == "odunc_al":

            mesaj += (
                f"\nÖdünç kayıt numarası: {sonuc['odunc_id']}"
            )

            self.spin_odunc_id.setValue(sonuc["odunc_id"])

        QMessageBox.information(
            self, "Başarılı", mesaj
        )

        self.formu_temizle(islem)
        self.kitaplari_listele()


    def kitaplari_listele(self):

        self.txt_arama.clear()

        self.istek_gonder({
            "islem": "listele"
        })


    def kitap_ara(self):

        self.istek_gonder({
            "islem": "ara",
            "aranan": self.txt_arama.text().strip()
        })


    def kitap_ekle(self):

        self.istek_gonder({
            "islem": "ekle",
            "kitap_adi": self.txt_kitap_adi.text().strip(),
            "yazar": self.txt_yazar.text().strip(),
            "isbn": self.txt_isbn.text().strip(),
            "adet": self.spin_adet.value()
        })


    def kitap_odunc_al(self):

        self.istek_gonder({
            "islem": "odunc_al",
            "isbn": self.txt_odunc_isbn.text().strip(),
            "kisi_adi": self.txt_kisi_adi.text().strip()
        })


    def kitap_iade_et(self):

        self.istek_gonder({
            "islem": "iade_et",
            "odunc_id": self.spin_odunc_id.value()
        })


    def closeEvent(self, event):

        if self.is_parcacigi is not None:

            self.statusBar().showMessage(
                "Devam eden işlemin tamamlanması gerekiyor."
            )

            event.ignore()

        else:
            event.accept()


if __name__ == "__main__":

    app = QApplication(sys.argv)

    stil_dosyasi = Path(__file__).resolve().parent / "stil.qss"

    app.setStyleSheet(stil_dosyasi.read_text(encoding="utf-8"))

    pencere = KutuphaneArayuz()
    pencere.show()

    sys.exit(app.exec_())