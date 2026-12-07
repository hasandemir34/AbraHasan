
import string
from collections import Counter #kaç kez o kelimeden var saymak için bir modül.

def analiz():

    with open("metin.txt", "r", encoding="utf-8") as metin:
        icerik = metin.read()

    tablo = str.maketrans("", "", string.punctuation)#noktalama muhabbeti
    kelimeSayisi = icerik.translate(tablo)

    kelimeSayisi = kelimeSayisi.lower()

    kelimeSayisi = kelimeSayisi.split() #metni kelimeler listesine çevirdim.

    count = len(kelimeSayisi)

    sayac = Counter(kelimeSayisi)
    encokGecen = sayac.most_common(1) #counterın saydıkları içerisinde en çok geçen kelimeyi bulup yazıyoz ekrana
    
    return count, encokGecen


def toplamHarfsayisi():

    with open("metin.txt", "r", encoding="utf-8") as metin:
        icerik = metin.read()

    tablo = str.maketrans("", "", string.punctuation)#noktalama muhabbeti
    kelimer = icerik.translate(tablo)

    kelimer = kelimer.strip() #baştaki ve sondaki boşlukları siler
    kelimer = kelimer.replace(" ", "") #yani boşluk gördüğün yerleri kaldır demek oluyor.
    kelimer = kelimer.replace("\n", "") #satır sonlarını kaldırır
    kelimer = kelimer.replace("\t", "") #tab karakterlerini kaldırır

    count = 0
    for a in kelimer:
        count += 1

    return count


def ortalamaUzunluk(kelimeSayisi: int, harfSayisi: int):

    if kelimeSayisi != 0:
        a = harfSayisi / kelimeSayisi
        return round(a,2) #noktadan sonra sadece 2 rakam gelsin diye
    else:
        return "kelime yok dai"


def cumleSayisi(): #noktalama bakarak cümle sayıcam

    with open("metin.txt", "r", encoding="utf-8") as metin:
        icerik = metin.read()

    count = 0

    for a in icerik:
        if a in ".!?": #nokta, ünlem ve soru işareti gördüğümüzde cümle sayısını artırıyoruz.
            count += 1

    return count
