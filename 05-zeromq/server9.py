
import zmq
import json

context = zmq.Context()

socket = context.socket(zmq.REP)
socket.bind("tcp://127.0.0.1:5555")

print("Sunucu hazır.")

while True:

    gelen = socket.recv_json()

    if gelen["islem"] == "veriGetir":

        with open("example.json", "r", encoding="utf-8") as dosya:
            veriler = json.load(dosya)

        socket.send_json({
            "kitaplar": veriler["kitaplar"]
        })
