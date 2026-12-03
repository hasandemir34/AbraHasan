import zmq  # ZeroMQ ile mesajlaşmayı sağlar.



context = zmq.Context()  # ZeroMQ çalışma ortamını oluşturur.

socket = context.socket(zmq.REQ)  # İstek gönderen istemci soketi.
#İstemci tarafı için soket açar. REQ, “request” yani istek gönderen taraf demektir.



socket.connect("tcp://127.0.0.1:5555")  # Sunucuya bağlanır.
#127.0.0.1, bu bilgisayarın kendisini ifade eder.
#Sunucunun adresine bağlanır. Adres ve port, sunucudaki bind satırıyla aynı olmalı.


socket.send_string("Merhaba sunucu!")  # Sunucuya mesaj gönderir.

cevap = socket.recv_string()  # Sunucudan gelecek yanıtı alır.
#gelen yanıtı cevap değişkenine koyar.

print("Sunucudan gelen:", cevap)  # Sunucu yanıtını ekrana yazar.
