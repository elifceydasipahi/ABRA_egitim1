import time
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))


# 1. Atbash eşleme tablosu

kucuk_alfabe = "abcçdefgğhıijklmnoöprsştuüvyz"
buyuk_alfabe = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"

alfabe = kucuk_alfabe + buyuk_alfabe

ters_alfabe = kucuk_alfabe[::-1] + buyuk_alfabe[::-1]

esleme = str.maketrans(alfabe, ters_alfabe)


# 2. Dosya okuma fonksiyonu
def dosya_oku(dosya_adi):
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        return dosya.read()


# 3. Dosya yazma fonksiyonu
def dosya_yaz(dosya_adi, metin):
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        dosya.write(metin)


# 4. Atbash şifreleme ve şifre çözme fonksiyonu
def sifre(metin):
    return metin.translate(esleme)


# 5. Süre ölçme fonksiyonu
def sure_olc(fonksiyon, *args):
    baslangic = time.perf_counter()
    sonuc = fonksiyon(*args)
    bitis = time.perf_counter()

    return sonuc, bitis - baslangic


# 6. Raporlama fonksiyonu
def rapor_yaz(islem, giris, cikis, sure):
    with open("rapor.txt", "a", encoding="utf-8") as dosya:
        dosya.write(
            f"İşlem türü: {islem}\n"
            f"Giriş dosyası: {giris}\n"
            f"Çıkış dosyası: {cikis}\n"
            f"İşlem süresi: {sure:.9f} saniye\n"
            f"{'-' * 40}\n"
        )


# 7. Ana program
def main():

    while True:

        print("\n===== ATBASH ŞİFRELEME PROGRAMI =====")
        print("1 - Metin şifrele")
        print("2 - Şifre çöz")
        print("3 - Çıkış")
        print("4 - klavyeden metin sifreleme")

        secim = input("Seçiminiz: ")

        if secim == "1":
            islem = "Şifreleme"
            cikis_dosyasi = "sifreli.txt"

        elif secim == "2":
            islem = "Şifre çözme"
            cikis_dosyasi = "cozulmus.txt"

        elif secim == "3":
            print("Program sonlandırıldı.")
            break

        elif secim == "4":
            islem = "sifreleme"
            cikis_dosyasi = "sifreli.txt"

        else:
            print("Geçersiz seçim!")
            continue

        try:
            if secim == "4":
                metin = input("metni gir: ")
                giris_dosyasi = "klavye"

            else:
                giris_dosyasi = input("giris dosyasinin adi : ")
                metin = dosya_oku(giris_dosyasi)

            sonuc, sure = sure_olc(sifre, metin)

            dosya_yaz(cikis_dosyasi, sonuc)

            rapor_yaz(islem, giris_dosyasi, cikis_dosyasi, sure)

            print(f"\n{islem} işlemi tamamlandı.")
            print(f"sonuc: {sonuc}")
            print(f"Çıkış dosyası: {cikis_dosyasi}")
            print(f"İşlem süresi: {sure:.9f} saniye")

        except FileNotFoundError:
            print("Dosya bulunamadı!")

        except (OSError, UnicodeError) as hata:
            print(f"Bir hata oluştu: {hata}")


if __name__ == "__main__":
    main()