from kutuphane import Kutuphane
from tempfile import TemporaryDirectory
from pathlib import Path


def kontrol(ad, kosul):
    if kosul:
        print(f"BAŞARILI | {ad}")
    else:
        print(f"BAŞARISIZ | {ad}")


with TemporaryDirectory() as klasor:

    kutuphane = Kutuphane(Path(klasor) / "test.json")

    veri = {
        "kitaplar": [],
        "odunc_kayitlari": []
    }

    kutuphane.json_yaz(veri)

    kontrol("JSON okuma ve yazma",
            kutuphane.json_oku() == veri)

    isbn = "1234567890123"

    # Kitap ekleme
    sonuc = kutuphane.kitap_ekle("Sefiller", "Victor Hugo", isbn, 1)
    kontrol("Kitap ekleme", sonuc["basarili"])

    # Kitap listeleme
    kontrol("Kitap listeleme",
            len(kutuphane.kitaplari_listele()) == 1)

    # Kitap arama
    kontrol("Kitap adına göre arama",
            len(kutuphane.kitap_ara("sefiller")) == 1)

    kontrol("Yazara göre arama",
            len(kutuphane.kitap_ara("victor")) == 1)

    kontrol("Olmayan kitabı arama",
            kutuphane.kitap_ara("bilinmeyen") == [])

    # Stok güncelleme
    sonuc = kutuphane.kitap_ekle("Sefiller", "Victor Hugo", isbn, 1)
    kontrol("Stok güncelleme", sonuc["basarili"])

    kontrol("Toplam stok kontrolü",
            kutuphane.kitaplari_listele()[0]["adet"] == 2)

    # Hatalı kitap ekleme
    sonuc = kutuphane.kitap_ekle("Sefiller", "Victor Hugo", isbn, -1)
    kontrol("Negatif adet kontrolü", not sonuc["basarili"])

    sonuc = kutuphane.kitap_ekle("Simyacı", "Paulo Coelho", isbn, 1)
    kontrol("ISBN çakışma kontrolü", not sonuc["basarili"])

    sonuc = kutuphane.kitap_ekle("", "Victor Hugo", isbn, 1)
    kontrol("Boş bilgi kontrolü", not sonuc["basarili"])

    # Ödünç alma
    sonuc = kutuphane.kitap_odunc_al(isbn, "Elif")
    kontrol("Kitap ödünç alma", sonuc["basarili"])

    kontrol("Ödünç kayıt numarası", sonuc.get("odunc_id") == 1)

    kontrol("Stok azaltma",
            kutuphane.kitaplari_listele()[0]["mevcut_adet"] == 1)

    sonuc = kutuphane.kitap_odunc_al(isbn, "Ceyda")
    kontrol("İkinci kitabı ödünç alma", sonuc["basarili"])

    # Stokta olmayan kitabı ödünç alma
    sonuc = kutuphane.kitap_odunc_al(isbn, "Ali")
    kontrol("Yetersiz stok kontrolü", not sonuc["basarili"])

    sonuc = kutuphane.kitap_odunc_al("0000000000000", "Ali")
    kontrol("Olmayan kitabı ödünç alma", not sonuc["basarili"])

    # Kitap iade etme
    sonuc = kutuphane.kitap_iade_et(1)
    kontrol("Kitap iade etme", sonuc["basarili"])

    kontrol("İade sonrası stok artırma",
            kutuphane.kitaplari_listele()[0]["mevcut_adet"] == 1)

    kontrol("İade kaydını güncelleme",
            kutuphane.json_oku()["odunc_kayitlari"][0]["iade_edildi"])

    # Hatalı iade işlemleri
    sonuc = kutuphane.kitap_iade_et(1)
    kontrol("Tekrar iade kontrolü", not sonuc["basarili"])

    sonuc = kutuphane.kitap_iade_et(999)
    kontrol("Olmayan kayıt kontrolü", not sonuc["basarili"])

    sonuc = kutuphane.kitap_iade_et(-1)
    kontrol("Geçersiz kayıt numarası", not sonuc["basarili"])