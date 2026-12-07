
import re  #sayma ve değişmeyi oto yapan bir modül bununla kolayca yazcaz.

def degistir(degisecek: str, yenisi: str):

    with open("metin.txt", "r", encoding="utf-8") as metin:
        icerik = metin.read()

    # Büyük-küçük harf duyarsız, tam kelime eşleşmesi
    yeni_icerik, degisim_sayisi = re.subn(
        rf"\b{re.escape(degisecek)}\b",
        lambda eslesme: yenisi,
        icerik,
        flags=re.IGNORECASE
    )

    # Değiştirilmiş metni yeni dosyaya kaydet
    with open("metin.txt", "w", encoding="utf-8") as metin:
        metin.write(yeni_icerik)

    return degisim_sayisi
