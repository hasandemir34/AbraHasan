import zmq
import signal

signal.signal(signal.SIGINT, signal.SIG_DFL) #ctrl+C ile kolayca kapatmak için lazım

context = zmq.Context()

socket = context.socket(zmq.REP)

socket.bind("tcp://127.0.0.1:5555")

print("Sunucu hazır...")

while True:

    veri = socket.recv_json()

    print("Gelen veri:", veri)

    if veri["islem"] == "kitap_ara":

        kitap_adi = veri["kitap_adi"]

        cevap = {
            "durum": "basarili",
            "mesaj": "Kitap bulundu",
            "kitap": kitap_adi
        }

    socket.send_json(cevap)