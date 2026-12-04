
import zmq
import json
import signal

signal.signal(signal.SIGINT, signal.SIG_DFL)

context = zmq.Context()

socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")

print("Sunucu hazır, istek bekleniyor...")


def veri_oku():

    with open("example.json", "r", encoding="utf-8") as dosya:
        veriler = json.load(dosya)

    return veriler


while True:

    gelen = socket.recv_json()

    print("Gelen istek:", gelen)

    islem = gelen["islem"]

    if islem == "veriGetir":

        try:
            veriler = veri_oku()

            cevap = {
                "durum": "basarili",
                "kitaplar": veriler["kitaplar"]
            }

        except Exception as hata:

            cevap = {
                "durum": "basarisiz",
                "mesaj": str(hata)
            }

    else:

        cevap = {
            "durum": "basarisiz",
            "mesaj": "Bilinmeyen işlem."
        }

    socket.send_json(cevap)
