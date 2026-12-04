import json
import zmq
import signal
signal.signal(signal.SIGINT,signal.SIG_DFL)


context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")
print("Sunucu hazır, istek bekleniyor...")

while True:
    istek = socket.recv_json()
    with open("example.json", encoding="utf-8") as dosya:
        veriler = json.load(dosya)

    if istek["islem"] == "veriListele":
        cevap = veriler


    elif istek["islem"] == "kitapAra":
        aranan = istek["arama"].casefold()
        cevap = {"kitaplar": []}

        for kitap in veriler["kitaplar"]:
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

        with open("example.json", "w", encoding="utf-8") as dosya:
            json.dump(veriler, dosya, ensure_ascii=False, indent=2)

        cevap = {"durum": "basarili", "mesaj": "Kitap başarıyla eklendi."}
    elif istek["islem"] == "oduncAl":
        kitap = None
        for kayit in veriler["kitaplar"]:
            if kayit["kitapid"] == istek["kitapid"]:
                kitap = kayit
                break

        if kitap is None:
            cevap = {"hata": "Kitap bulunamadı."}
        elif kitap["kitapStok"] == 0:
            cevap = {"hata": "Kitaptan rafta yok."}
        else:
            kitap["kitapStok"] -= 1
            kitap["kitapDurumu"] = "Rafta" if kitap["kitapStok"] > 0 else "Ödünçte"

            with open("example.json", "w", encoding="utf-8") as dosya:
                json.dump(veriler, dosya, ensure_ascii=False, indent=2)

            cevap = {"durum": "basarili", "mesaj": "Kitap ödünç verildi."}
    elif istek["islem"] == "iadeEt":
        kitap = None
        for kayit in veriler["kitaplar"]:
            if kayit["kitapid"] == istek["kitapid"]:
                kitap = kayit
                break

        if kitap is None:
            cevap = {"hata": "Kitap bulunamadı."}
        else:
            kitap["kitapStok"] += 1
            kitap["kitapDurumu"] = "Rafta"

            with open("example.json", "w", encoding="utf-8") as dosya:
                json.dump(veriler, dosya, ensure_ascii=False, indent=2)

            cevap = {"durum": "basarili", "mesaj": "Kitap iade alındı."}
    else:
        cevap = {"hata": "Geçersiz işlem isteği."}

    socket.send_json(cevap)