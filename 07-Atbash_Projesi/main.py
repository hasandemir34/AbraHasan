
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









#önceki projede kullanılan translate ile hızlıca yapılır ama uzun yoldan yapcam.
def main():

     
     while True:
        print("\n--- ATBASH ŞİFRELEME ---")
        print("1 - Şifre çöz")
        print("2 - Şifrele")
        print("3 - Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":
            
            with open("metin.txt", "r", encoding="utf-8") as metin:
                gelen = metin.read()

            sonuc = ""

            for a in gelen:
                if a.islower() and a in tersten_kucuk:
                    indexi = tersten_kucuk.index(a)
                    sonuc += turk_alfabesi_kucuk[indexi]

                elif a.isupper() and a in tersten_buyuk:
                    indexi = tersten_buyuk.index(a)
                    sonuc += turk_alfabesi_buyuk[indexi]

                else:
                    sonuc += a

            with open("sifresiz.txt", "w", encoding="utf-8") as sifreli:
                sifreli.write(sonuc)
            print("Verilen şifre çözüldü.")

        elif secim == "2":

            with open("metin.txt", "r", encoding="utf-8") as metin:
                gelen = metin.read()

            sonuc = ""

            for a in gelen:
                if a.islower() and a in turk_alfabesi_kucuk:
                    indexi = turk_alfabesi_kucuk.index(a)
                    sonuc += tersten_kucuk[indexi]

                elif a.isupper() and a in turk_alfabesi_buyuk:
                    indexi = turk_alfabesi_buyuk.index(a)
                    sonuc += tersten_buyuk[indexi]

                else:
                    sonuc += a

            with open("sifreli.txt", "w", encoding="utf-8") as sifreli:
                sifreli.write(sonuc)
            print("Verilen metin şifrelendi")

        
        elif secim == "3":
            print("Programdan çıkılıyor...")
            break



if __name__=="__main__":
    main()