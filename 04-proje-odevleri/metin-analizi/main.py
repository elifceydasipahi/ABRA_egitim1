import re
import time
from collections import Counter


# 1. Süre ölçme
def sure_olc(fonksiyon, *args):
    baslangic = time.perf_counter()
    sonuc = fonksiyon(*args)
    sure = time.perf_counter() - baslangic
    return sonuc, sure


# 2. Metin alma
def metin_al():
    print("1 - Klavyeden metin gir")
    print("2 - Dosyadan metin oku")

    secim = input("Seçiminiz: ")

    if secim == "1":
        return input("Metni giriniz: ")

    elif secim == "2":
        dosya_adi = input("Dosya adını giriniz: ")

        with open(dosya_adi, "r", encoding="utf-8") as dosya:
            return dosya.read()

    else:
        raise ValueError("Geçersiz seçim!")


# 3. Metin analizi
def metin_analiz(metin):

    kelimeler = re.findall(r"\b[^\W\d_]+\b", metin.lower())

    kelime_sayisi = len(kelimeler)

    en_sik = Counter(kelimeler).most_common(1)

    cumleler = re.split(r"[.!?]+", metin)

    cumle_sayisi = len([c for c in cumleler if c.strip()])

    if kelime_sayisi > 0:
        ortalama = sum(map(len, kelimeler)) / kelime_sayisi
        en_sik_kelime, tekrar_sayisi = en_sik[0]
    else:
        ortalama = 0
        en_sik_kelime = "Yok"
        tekrar_sayisi = 0

    return {
        "Toplam kelime sayısı": kelime_sayisi,
        "En sık kullanılan kelime": en_sik_kelime,
        "Tekrar sayısı": tekrar_sayisi,
        "Cümle sayısı": cumle_sayisi,
        "Ortalama kelime uzunluğu": round(ortalama, 2)
    }


# 4. Kelime arama
def kelime_ara(metin, kelime):

    desen = r"\b" + re.escape(kelime) + r"\b"

    eslesmeler = re.findall(desen, metin, re.IGNORECASE)

    return len(eslesmeler)


# 5. Kelime değiştirme
def kelime_degistir(metin, eski, yeni):

    desen = r"\b" + re.escape(eski) + r"\b"

    return re.subn(
        desen, lambda _: yeni, metin, flags=re.IGNORECASE
    )


# 6. Dosyaya kaydetme
def dosya_kaydet(dosya_adi, icerik):

    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        dosya.write(icerik)


# 7. Rapor oluşturma
def rapor_olustur(sonuclar):

    rapor = "----- İŞLEM RAPORU -----\n\n"

    for baslik, deger in sonuclar.items():
        rapor += f"{baslik}: {deger}\n"

    dosya_kaydet("operation_report.txt", rapor)

    print("\n" + rapor)


# 8. Ana program
def main():

    try:
        metin = metin_al()

        if not metin.strip():
            print("Metin boş olamaz!")
            return

        # Metin analizi
        sonuclar, analiz_suresi = sure_olc(metin_analiz, metin)

        # Kelime arama
        aranan = input("Aranacak kelime: ").strip()

        if not aranan:
            print("Aranacak kelime boş olamaz!")
            return

        eslesme, arama_suresi = sure_olc(kelime_ara, metin, aranan)

        print(f"Eşleşme sayısı: {eslesme}")

        # Kelime değiştirme
        degisen_sayi = 0
        degistirme_suresi = 0
        yeni_kelime = "Değiştirilmedi"

        if eslesme > 0:

            onay = input("Kelime değiştirilsin mi? (e/h): ")

            if onay.lower() == "e":

                yeni_kelime = input("Yeni kelime: ")

                sonuc, degistirme_suresi = sure_olc(kelime_degistir, metin, aranan, yeni_kelime)

                guncel_metin, degisen_sayi = sonuc

                dosya_kaydet("updated_text.txt", guncel_metin)

        # Sonuçları birleştirme
        sonuclar.update({
            "Aranan kelime": aranan,
            "Eşleşme sayısı": eslesme,
            "Yeni kelime": yeni_kelime,
            "Değiştirilen kelime sayısı": degisen_sayi,
            "Analiz süresi": f"{analiz_suresi:.9f} saniye",
            "Arama süresi": f"{arama_suresi:.9f} saniye",
            "Değiştirme süresi": f"{degistirme_suresi:.9f} saniye"
        })

        rapor_olustur(sonuclar)

    except (OSError, ValueError) as hata:
        print(f"Hata: {hata}")


if __name__ == "__main__":
    main()