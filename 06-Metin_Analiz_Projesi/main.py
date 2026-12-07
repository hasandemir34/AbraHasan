import search
from metinekle import metinekle
from metinoku import oku

import time






def main():
    b=""  #b nin kapsamını genişletmek için en tepeye yazdım.
    while True:
        print("="*50)
        print("METİN ANALİZİ")
        print("="*50)
        print("1 - Metin gir \n2 - TXT dosyasından metin oku \n3 - Metin analizi yap\n4 - Kelime ara \n5 - Kelime değiştir \n6 - İşlem raporunu görüntüle\n0 - Programdan çık ")
        try:
            a=int(input("Seçim: "))
        except ValueError:
             print("Sadece sayı giriniz!")
             continue #hatalı girişte başa yolluyom döngüyü
        if (a==0):
            print( "çıkış yapılıyor")
            break
        elif(a==1):
                b=input("Metin giriniz: ")   
                metinekle(b)
                print("metniniz eklendi")
        elif(a==2):
            oku() 
        elif(a==3):
            pass
        elif(a==4):
            aranan = input("Aranacak kelimeyi girin: ").lower()
            tekrar=search.arama(aranan)
            print(f"{aranan} kelimesi dosyamızda {tekrar} kez geçiyor.")
        elif(a==5):
            degisen=input("değişmesini istediğiniz kelimeyi girin: ")
            yeniKelime=input("gelmesini istediğiniz kelimeyi girin: ")
        elif(a==6):
            pass
        else:
            print("Geçerli bir sayı giriniz!")
        


if __name__ == "__main__": #bunun hata vermememsi için tanımlamadan sonra kullanılması lazım.
    main()