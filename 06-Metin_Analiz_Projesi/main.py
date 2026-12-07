import search
from metinekle import metinekle
from metinoku import oku
from replace import degistir

import time


def main():
    while True:
        print("=" * 50)
        print("METİN ANALİZİ")
        print("=" * 50)
        print("1 - Metin gir \n2 - TXT dosyasından metin oku \n3 - Metin analizi yap\n4 - Kelime ara \n5 - Kelime değiştir \n6 - İşlem raporunu görüntüle\n0 - Programdan çık ")
        try:
            a = int(input("Seçim: "))
        except ValueError:
            print("Sadece sayı giriniz!")
            continue  # hatalı girişte başa yolluyom döngüyü

        if a == 0 or a=="q":
            print("çıkış yapılıyor")
            break

        if a not in  ([1, 2, 3, 4, 5, 6]):
            print("Geçerli bir sayı giriniz!")
            continue

        # Seçilen işlem çalıştıktan sonra tekrar / ana menü kontrolü
        while True:
            if a == 1:
                b = input("Metin giriniz: ")
                metinekle(b)
                print("metniniz eklendi")
            elif a == 2:
                print(oku())
            elif a == 3:
                pass
            elif a == 4:
                aranan = input("Aranacak kelimeyi girin: ").lower()
                tekrar = search.arama(aranan)
                print(f"{aranan} kelimesi dosyamızda {tekrar} kez geçiyor.")
            elif a == 5:
                degisecek = input("değişmesini istediğiniz kelimeyi girin: ")
                yenisi = input("gelmesini istediğiniz kelimeyi girin: ")
                a=degistir(degisecek,yenisi)
                print(f"değişlik yapıldı ve değişen kelime sayısı {a}")
            elif a == 6:
                pass

            while True:
                secim = input("\nBu işlemi tekrar yapmak için 'T', ana menüye dönmek için 'M' giriniz: ").strip().upper()
                if secim in ["T", "M"]:
                    break
                print("Hatalı giriş! Sadece 'T' veya 'M' giriniz.")

            if secim == "M":
                break


if __name__ == "__main__":  # bunun hata vermememsi için tanımlamadan sonra kullanılması lazım.
    main()
