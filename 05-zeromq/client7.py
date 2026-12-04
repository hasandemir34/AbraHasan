import zmq
import signal
import json


context=zmq.Context()
socket=context.socket(zmq.REQ)
socket.connect("tcp://127.0.0.1:5555")
print("sunucu hazır")


istek = {
    "islem": "odunc_al",
    "id": 1
}

socket.send_json(istek)
cevap = socket.recv_string()

print(cevap)

socket.close()#boş yere açık kalmaması için kapatcak önce bağlantıyı sonra yolu
context.term()