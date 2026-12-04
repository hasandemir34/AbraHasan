import zmq

context = zmq.Context()

socket = context.socket(zmq.REQ)

socket.connect("tcp://127.0.0.1:5555")

istek = {
    "islem": "kitap_ekle",
    "kitap_adi": "Python'a Giriş",
    "yazar": "Ahmet"
}

socket.send_json(istek)

cevap = socket.recv_json()

print(cevap)