import zmq

#kitap güncellemek için kullanıldı


context=zmq.Context()
socket=context.socket(zmq.REQ)
socket.connect("tcp://127.0.0.1:5555")
print("istemci hazır")


istek={   #tüm kitapları alıp bakıcaz.
    "islem": "kitap_sil",
    "id":1,
    "kitap_adi":"hasan güncel"
}

socket.send_json(istek)#isteği gönderiyor.



cevap = socket.recv_json()
print(cevap)
socket.close()
context.term()