import string #bu kütüp noktalamaları silmek için

def degistir(degisecek:str,yenisi:str):
    with open("metin.txt", "r",encoding="utf-8") as metin:
        icerik=metin.read()

    icerik = icerik.lower()
        
    # Noktalama işaretlerini temizle
    tablo = str.maketrans("", "", string.punctuation)
    icerik = icerik.translate(tablo)    
        # Kelimelere ayır
    icerik_ayrilmis = icerik.split()

    for a in icerik_ayrilmis:
        if (degisecek==a):
            a==yenisi

    with open("metin.txt", "w",encoding="utf-8") as metin:
        metin.write(icerik_ayrilmis)

            
    
