import string

#burada re modülünü kullanmadan yaptık. o yüzden uzun kodlar

def arama(kelime: str):
    with open("metin.txt", "r", encoding="utf-8") as metin:
        icerik = metin.read()

    # Büyük harfleri küçült
    icerik = icerik.lower()
    kelime = kelime.lower()

    # Noktalama işaretlerini temizle
    tablo = str.maketrans("", "", string.punctuation)
    icerik = icerik.translate(tablo)
    kelime = kelime.translate(tablo)

    # Kelimelere ayır
    icerik_ayrilmis = icerik.split()

    count = 0

    for a in icerik_ayrilmis:
        if kelime == a:
            count += 1

    return count