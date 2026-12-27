import json
from pathlib import Path
import zmq
import signal
signal.signal(signal.SIGINT,signal.SIG_DFL)



context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")#tcp ile iletişimde kullanılan ağ protokolünü tanımladık.
print("Sunucu hazır, istek bekleniyor...") #hazır bağlantı komutları


while True:

    istek = socket.recv_json()

    try:
        if istek.get("islem") == "listele":

            with (Path(__file__).parent / "hesap.json").open("r", encoding="utf-8") as dosya:
                #C:/Proje/hesap.json
                cevap = json.load(dosya)
        else:
            cevap = {"hata": "Geçersiz işlem isteği."}
    except Exception as hata:
        cevap = {"hata": f"Hesap verileri okunamadı: {hata}"}

    socket.send_json(cevap)