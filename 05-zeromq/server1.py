import zmq  # ZeroMQ ile mesajlaşmayı sağlar.

import signal#ctrl+c ile kapama için gerekli
signal.signal(signal.SIGINT, signal.SIG_DFL)

context = zmq.Context()  # ZeroMQ çalışma ortamını oluşturur.

socket = context.socket(zmq.REP)  # İstekleri alıp yanıtlayan sunucu soketi.
#Sunucu tarafı için bir iletişim soketi açar. REP, “reply” yani yanıt veren taraf demektir.

socket.bind("tcp://127.0.0.1:5555")  # Sunucuyu bu adres ve portta başlatır.

print("Sunucu hazır...")  # Sunucunun çalıştığını bildirir.

while True:

    mesaj = socket.recv_string()  # İstemciden gelen mesajı bekler ve alır.
    #İstemciden mesaj gelene kadar bekler. Mesaj geldiğinde onu mesaj değişkenine koyar.

    print("Gelen mesaj:", mesaj)  # Alınan mesajı ekrana yazar.

    socket.send_string("Merhaba istemci!")  # İstemciye yanıt gönderir.
