from datetime import datetime
import time

turk_alfabesi_kucuk = [
    'a', 'b', 'c', 'ç', 'd', 'e', 'f', 'g', 'ğ', 'h', 
    'ı', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'ö', 'p', 
    'r', 's', 'ş', 't', 'u', 'ü', 'v', 'y', 'z'
]

turk_alfabesi_buyuk = [
    'A', 'B', 'C', 'Ç', 'D', 'E', 'F', 'G', 'Ğ', 'H', 
    'I', 'İ', 'J', 'K', 'L', 'M', 'N', 'O', 'Ö', 'P', 
    'R', 'S', 'Ş', 'T', 'U', 'Ü', 'V', 'Y', 'Z'
]

tersten_kucuk=turk_alfabesi_kucuk[::-1]
tersten_buyuk=turk_alfabesi_buyuk[::-1]


def oku(a):
    with open(a, "r", encoding="utf-8") as metin:
        gelen = metin.read()
        return gelen
    
def yaz(b,c:str): #write string bekliyor ve bizde gelenleri bir metin içinde kayıt ediyoz.
   with open(b, "w", encoding="utf-8") as sifreli:
        sifreli.write(c)



def raporla(islemTür:str,islenenMetin,yazılanMetin,süre:float):
    tarih_saat = datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    with open("rapor.txt","a",encoding="utf-8") as rapor:
        rapor.write(f"{islemTür} İşlemi Hakkında \n")
        rapor.write(f"İşlem Tarihi: {tarih_saat}\n")
        rapor.write(f"{islenenMetin} dosyasındaki yazı {yazılanMetin} dosyasına kayıt edildi.\n")
        rapor.write(f"Toplam geçen süre:  {süre:.3f}\n\n")#moktadan sonra 3 hane

#önceki projede kullanılan translate ile hızlıca yapılır ama uzun yoldan yapcam.
def main():

     while True:
        print("\n--- ATBASH ŞİFRELEME ---")
        print("1 - Şifre çöz")
        print("2 - Şifrele")
        print("3 - Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":

            sonuc = ""
            basla=time.perf_counter()
            gelen=oku("metin.txt")
            for a in gelen:

                if a.islower() and a in tersten_kucuk:
                    indexi = tersten_kucuk.index(a)
                    sonuc += turk_alfabesi_kucuk[indexi]

                elif a.isupper() and a in tersten_buyuk:
                    indexi = tersten_buyuk.index(a)
                    sonuc += turk_alfabesi_buyuk[indexi]

                else:
                    sonuc += a

            yaz("sifresiz.txt",sonuc)
            bitis=time.perf_counter()
            zaman=bitis-basla
            print("Verilen şifre çözüldü.")
            raporla("Şifre Çözme","Metin.txt","Sifresiz.txt",zaman)

        elif secim == "2":

            sonuc = ""
            basla=time.perf_counter()
            gelen=oku("metin.txt")
           

            for a in gelen:
                if a.islower() and a in turk_alfabesi_kucuk:
                    indexi = turk_alfabesi_kucuk.index(a)
                    sonuc += tersten_kucuk[indexi]

                elif a.isupper() and a in turk_alfabesi_buyuk:
                    indexi = turk_alfabesi_buyuk.index(a)
                    sonuc += tersten_buyuk[indexi]

                else:
                    sonuc += a

            yaz("sifreli.txt",sonuc)
            bitis=time.perf_counter()
            zaman=bitis-basla
            raporla("Şifreleme","Metin.txt","Sifreli.txt",zaman)
            print("Verilen metin şifrelendi")

        elif secim == "3":
            print("Programdan çıkılıyor...")
            break

if __name__=="__main__":
    main()