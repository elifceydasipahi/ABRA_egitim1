import zmq
from kutuphane import Kutuphane


class KutuphaneSunucu:

    def __init__(self):
        self.kutuphane = Kutuphane()

        self.context = zmq.Context()
        self.socket = self.context.socket(zmq.REP)

        self.socket.bind("tcp://127.0.0.1:5555")

    def istek_isle(self, istek):

        islem = istek.get("islem")

        if islem == "listele":
            return {
                "basarili": True,
                "veri": self.kutuphane.kitaplari_listele()
            }

        elif islem == "ara":
            return {
                "basarili": True,
                "veri": self.kutuphane.kitap_ara(istek["aranan"])
            }

        elif islem == "ekle":
            return self.kutuphane.kitap_ekle(
                istek["kitap_adi"],
                istek["yazar"],
                istek["isbn"],
                istek["adet"]
            )

        elif islem == "odunc_al":
            return self.kutuphane.kitap_odunc_al(
                istek["isbn"],
                istek["kisi_adi"]
            )

        elif islem == "iade_et":
            return self.kutuphane.kitap_iade_et(
                istek["odunc_id"]
            )

        else:
            return {
                "basarili": False,
                "mesaj": "Geçersiz işlem."
            }

    def baslat(self):

        print("Kütüphane sunucusu çalışıyor...")

        try:
            while True:

                try:
                    istek = self.socket.recv_json()

                    sonuc = self.istek_isle(istek)

                except (KeyError, TypeError, ValueError, AttributeError):
                    sonuc = {
                        "basarili": False,
                        "mesaj": "Geçersiz istek veya veri."
                    }

                except OSError:
                    sonuc = {
                        "basarili": False,
                        "mesaj": "Dosya işleminde hata oluştu."
                    }

                self.socket.send_json(sonuc)

        except KeyboardInterrupt:
            print("Sunucu durduruldu.")

        finally:
            self.socket.close()
            self.context.term()

if __name__ == "__main__":
    sunucu = KutuphaneSunucu()
    sunucu.baslat()