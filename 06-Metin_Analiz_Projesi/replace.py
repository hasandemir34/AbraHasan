
import re  #sayma ve değişmeyi oto yapan bir modül bununla kolayca yazcaz.

def degistir(degisecek: str, yenisi: str):

    with open("metin.txt", "r", encoding="utf-8") as metin:
        icerik = metin.read()

    # Büyük-küçük harf duyarsız, tam kelime eşleşmesi
    yeni_icerik, degisim_sayisi = re.subn(   #subn ile hem değiştirip hem de sayıyorum değişiklik sayısını
        rf"\b{re.escape(degisecek)}\b",#tam olarak ne değişecek söylüyoz escape ile noktalama işaretlerini görmezden geliyo
        lambda eslesme: yenisi,  #bulunan kelime yerine yazılacak belirtilir
        icerik,
        flags=re.IGNORECASE #büyük küçük harf duyarını kapar
    )

    # Değiştirilmiş metni yeni dosyaya kaydet
    with open("metin.txt", "w", encoding="utf-8") as metin:
        metin.write(yeni_icerik)

    return degisim_sayisi
