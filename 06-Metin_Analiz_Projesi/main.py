import search
from metinekle import metinekle
from metinoku import oku
from replace import degistir
import analyzer #tüm fonkları içeri aldım uğraşmadan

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

        if a == 0:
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
                baslangic = time.perf_counter()
                kelime_sayisi, encok_gecen = analyzer.analiz()
                harf_sayisi = analyzer.toplamHarfsayisi()
                ortalamaHarf = analyzer.ortalamaUzunluk(kelime_sayisi, harf_sayisi)
                cumle_sayisi = analyzer.cumleSayisi()

                bitis = time.perf_counter()
                analiz_suresi = bitis - baslangic
                print(f"Analiz süresi: {analiz_suresi:.3f} saniye")
                
                print("\n--- METİN ANALİZ SONUÇLARI ---")
                print(f"Toplam kelime sayısı: {kelime_sayisi}")

                if encok_gecen:
                    kelime, tekrar = encok_gecen[0]
                    print(f"En çok kullanılan kelime: {kelime} ({tekrar} kez)")
                else:
                    print("Metinde kelime bulunamadı.")
                
                print(f"Toplam harf sayısı: {harf_sayisi}")
                print(f"Ortalama kelime uzunluğu: {ortalamaHarf}")
                print(f"Cümle sayısı: {cumle_sayisi}")
            elif a == 4:
                aranan = input("Aranacak kelimeyi girin: ").lower()
                tekrar = search.arama(aranan)
                print(f"{aranan} kelimesi dosyamızda {tekrar} kez geçiyor.")
            elif a == 5:
                degisecek = input("değişmesini istediğiniz kelimeyi girin: ")
                yenisi = input("gelmesini istediğiniz kelimeyi girin: ")
                degisimSayisi=degistir(degisecek,yenisi)
                print(f"değişlik yapıldı ve değişen kelime sayısı {degisimSayisi}")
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
