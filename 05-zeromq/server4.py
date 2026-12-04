import zmq
import json
import signal
signal.signal(signal.SIGINT,signal.SIG_DFL)#• İki parametre alır: Hangi sinyal? ve Ne yapılacak?
#signal.SIGINT: Signal Interrupt (Kesme Sinyali) demektir. Terminalde Ctrl + C yaptığınızda işletim sisteminin programa gönderdiği durdurma sinyalidir

#signal.SIG_DFL: Signal Default (Varsayılan Davranış) demektir. Python'ın kendi hata mekanizmasını devre dışı bırakıp, kontrolü doğrudan işletim sisteminin varsayılan kuralına (yani programı sorgusuz sualsiz hemen sonlandırmaya) bırakır.

context = zmq.Context()

socket = context.socket(zmq.REP)

socket.bind("tcp://127.0.0.1:5555")

print("Sunucu hazır...")

while True:

    veri = socket.recv_json()

    if veri["islem"] == "kitap_ekle":

        with open("example.json", "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)

        yeni_kitap = {
            "id": len(veriler["kitaplar"]) + 1,
            "kitap_adi": veri["kitap_adi"],
            "yazar": veri["yazar"]
        }

        veriler["kitaplar"].append(yeni_kitap)

        with open("example.json", "w", encoding="utf-8") as dosya:#utf-8 de türkçe karakterler için.
            json.dump(veriler, dosya, ensure_ascii=False, indent=4) #ensure kısmı türkçe karakterler için

        cevap = {
            "durum": "basarili",
            "mesaj": "Kitap başarıyla eklendi"
        }

    else:

        cevap = {
            "durum": "basarisiz",
            "mesaj": "Bilinmeyen işlem"
        }

    socket.send_json(cevap)