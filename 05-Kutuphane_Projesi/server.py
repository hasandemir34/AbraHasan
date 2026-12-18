import json
import zmq
import signal
from pathlib import Path

signal.signal(signal.SIGINT,signal.SIG_DFL)

veri_dosyasi = Path(__file__).with_name("example.json")

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")#tcp ile iletişimde kullanılan ağ protokolünü tanımladık.
print("Sunucu hazır, istek bekleniyor...") #hazır bağlantı komutları


#burada gelen istek ile işlemler yapıldı ve istemciye cevap gönderildi.
while True:

    istek = socket.recv_json()#gelen json ile istek kabul edilir.

    with veri_dosyasi.open("r", encoding="utf-8") as dosya:
        veriler = json.load(dosya) #Dosyanın içindeki bilgileri Python verisine dönüştürüyor.

    if istek["islem"] == "veriListele":
        cevap = veriler


    elif istek["islem"] == "kitapAra":
        aranan = istek["arama"].casefold()#Büyük ve küçük harf farkını ortadan kaldırarak karşılaştırma yapmamızı sağlıyor.
        cevap = {"kitaplar": []} #aramaya başlamadan önce elimizdeki kutuyu boş olarak hazırlama işlemidir.

        for kitap in veriler["kitaplar"]:#jsonda yazan liste ismi kitaplar
            kitap_adi = kitap["kitapAdi"].casefold()
            kitap_yazari = kitap["kitapYazari"].casefold()
            if aranan in kitap_adi or aranan in kitap_yazari:
                cevap["kitaplar"].append(kitap)


    elif istek["islem"] == "kitapEkle":
        kitaplar = veriler["kitaplar"]
        stok = istek["kitapStok"]
        yeni_id = max((kitap["kitapid"] for kitap in kitaplar), default=0) + 1

        kitaplar.append({
            "kitapid": yeni_id,
            "kitapAdi": istek["kitapAdi"],
            "kitapYazari": istek["kitapYazari"],
            "kitapDurumu": "Rafta" if stok > 0 else "Ödünçte",
            "kitapStok": stok,
        })

        with veri_dosyasi.open("w", encoding="utf-8") as dosya:
            json.dump(veriler, dosya, ensure_ascii=False, indent=2)

        cevap = {"durum": "basarili", "mesaj": "Kitap başarıyla eklendi."}

    elif istek["islem"] == "oduncAl":
        kitap = None
        for kayit in veriler["kitaplar"]:
            if kayit["kitapid"] == istek["kitapid"]:
                kitap = kayit
                break  #aradığımız kitabı bulduğumuz an break sonrasında çalışmasına gerek yok.

        if kitap is None:
            cevap = {"hata": "Kitap bulunamadı."}
        elif kitap["kitapStok"] == 0:
            cevap = {"hata": "Kitaptan rafta yok."}
        else:
            kitap["kitapStok"] -= 1
            kitap["kitapDurumu"] = "Rafta" if kitap["kitapStok"] > 0 else "Ödünçte"

            with veri_dosyasi.open("w", encoding="utf-8") as dosya:
                json.dump(veriler, dosya, ensure_ascii=False, indent=2)

            cevap = {"durum": "basarili", "mesaj": "Kitap ödünç verildi."}

    elif istek["islem"] == "iadeEt":
        kitap = None #1.  En başta None diyerek değişkeni garantili bir şekilde oluşturmuş oluruz.
        #bulursam içini dolduracağım, bulamazsam boş kaldığını anlayacağım
        for kayit in veriler["kitaplar"]:
            if kayit["kitapid"] == istek["kitapid"]:
                kitap = kayit
                break

        if kitap is None:
            cevap = {"hata": "Kitap bulunamadı."}
        else:
            kitap["kitapStok"] += 1
            kitap["kitapDurumu"] = "Rafta"

            with veri_dosyasi.open("w", encoding="utf-8") as dosya:
                json.dump(veriler, dosya, ensure_ascii=False, indent=2)

            cevap = {"durum": "basarili", "mesaj": "Kitap iade alındı."}
    else:
        cevap = {"hata": "Geçersiz işlem isteği."}

    socket.send_json(cevap)