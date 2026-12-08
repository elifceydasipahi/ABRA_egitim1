import json
from pathlib import Path

class Kutuphane:

    def __init__(self, dosya_adi="ornek.json"):
        self.dosya_adi = Path(__file__).resolve().parent / dosya_adi

    def json_oku(self):
        with open(self.dosya_adi, "r", encoding="utf-8") as dosya:
            return json.load(dosya)

    def json_yaz(self, veri):
        with open(self.dosya_adi, "w", encoding="utf-8") as dosya:
            json.dump(veri, dosya, ensure_ascii=False, indent=4)

    def kitaplari_listele(self):
        veri = self.json_oku()
        return veri["kitaplar"]

    def kitap_ara(self, aranan):
        aranan = aranan.lower()

        return [
            kitap for kitap in self.kitaplari_listele()
            if aranan in kitap["kitap_adi"].lower()
            or aranan in kitap["yazar"].lower()
        ]

    def kitap_ekle(self, kitap_adi, yazar, isbn, adet):

        if not kitap_adi.strip() or not yazar.strip() or not isbn.strip():
            return {"basarili": False, "mesaj": "Kitap bilgileri boş bırakılamaz."}
        
        if type(adet) != int or adet <= 0:
            return {"basarili": False, "mesaj": "Kitap adedi pozitif tam sayı olmalıdır."}

        veri = self.json_oku()

        for kitap in veri["kitaplar"]:
            if kitap["isbn"] == isbn:

                if kitap["kitap_adi"] != kitap_adi or kitap["yazar"] != yazar:
                    return {"basarili": False, "mesaj": "ISBN numarası başka bir kitapla eşleşiyor."}
                
                kitap["adet"] += adet
                kitap["mevcut_adet"] += adet

                self.json_yaz(veri)

                return {"basarili": True, "mesaj": "Kitap stoku güncellendi."}

        yeni_kitap = {
            "isbn": isbn,
            "kitap_adi": kitap_adi,
            "yazar": yazar,
            "adet": adet,
            "mevcut_adet": adet
        }

        veri["kitaplar"].append(yeni_kitap)

        self.json_yaz(veri)

        return {"basarili": True, "mesaj": "Kitap başarıyla eklendi."}

    def kitap_odunc_al(self, isbn, kisi_adi):

        if not isbn.strip() or not kisi_adi.strip():
            return {"basarili": False, "mesaj": "Bilgiler boş bırakılamaz."}

        veri = self.json_oku()

        for kitap in veri["kitaplar"]:

            if kitap["isbn"] == isbn:

                if kitap["mevcut_adet"] <= 0:
                    return {"basarili": False, "mesaj": "Ödünç alınabilecek kitap bulunmuyor."}

                kitap["mevcut_adet"] -= 1

                odunc_id = len(veri["odunc_kayitlari"]) + 1

                yeni_kayit = {
                    "odunc_id": odunc_id,
                    "isbn": isbn,
                    "kisi_adi": kisi_adi,
                    "iade_edildi": False
                }

                veri["odunc_kayitlari"].append(yeni_kayit)

                self.json_yaz(veri)

                return {
                    "basarili": True,
                    "mesaj": "Kitap ödünç verildi.",
                    "odunc_id": odunc_id
}
        return {"basarili": False, "mesaj": "Kitap bulunamadı."}

    def odunc_kaydi_bul(self, veri, odunc_id):
        for kayit in veri["odunc_kayitlari"]:
            if kayit["odunc_id"] == odunc_id:
                return kayit

        return None

    def kitap_iade_et(self, odunc_id):

        if type(odunc_id) != int or odunc_id <= 0:
            return {"basarili": False, "mesaj": "Geçersiz kayıt numarası."}

        veri = self.json_oku()

        kayit = self.odunc_kaydi_bul(veri, odunc_id)

        if kayit is None:
            return {"basarili": False, "mesaj": "Ödünç kaydı bulunamadı."}

        if kayit["iade_edildi"]:
            return {"basarili": False, "mesaj": "Bu kitap zaten iade edilmiş."}

        for kitap in veri["kitaplar"]:

            if kitap["isbn"] == kayit["isbn"]:

                if kitap["mevcut_adet"] >= kitap["adet"]:
                    return {"basarili": False, "mesaj": "Stok bilgisi hatalı."}

                kitap["mevcut_adet"] += 1
                kayit["iade_edildi"] = True

                self.json_yaz(veri)

                return {"basarili": True, "mesaj": "Kitap başarıyla iade edildi."}

        return {"basarili": False, "mesaj": "İade edilecek kitap bulunamadı."}