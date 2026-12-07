import time






def main():
    while True:
        print("="*50)
        print("METİN ANALİZİ")
        print("="*50)
        print("1 - Metin gir \n2 - TXT dosyasından metin oku \n3 - Metin analizi yap\n4 - Kelime ara \n5 - Kelime değiştir \n6 - İşlem raporunu görüntüle\n0 - Programdan çık ")
        try:
            a=int(input("Seçim: "))
        except ValueError as e:
             print("Sadece sayı giriniz!"+ e)
             
        if (a==0):
            print( "çıkış yapılıyor")
            break
        elif(a==1):
            b=input("Metin giriniz: ")
        elif(a==2):
            pass
        elif(a==3):
            pass
        elif(a==4):
                    pass
        elif(a==5):
                    pass
        elif(a==6):
            pass
        else:
            print("Geçerli bir sayı giriniz!")
        












if __name__ == "__main__": #bunun hata vermememsi için tanımlamadan sonra kullanılması lazım.
    main()