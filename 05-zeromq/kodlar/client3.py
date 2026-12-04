import zmq

# ZeroMQ ile mesajlaşmak için gerekli ortamı oluşturur.
context = zmq.Context()

# REQ soketi: sunucuya istek gönderir ve yanıt bekler.
socket = context.socket(zmq.REQ)

# Sunucunun adresine ve 5555 portuna bağlanır.
socket.connect("tcp://127.0.0.1:5555")

# Sunucuya gönderilecek isteği sözlük olarak hazırlar.
# "islem" sunucunun hangi işi yapacağını belirtir.
# Kitap adı ve yazar istekte taşınır ama sunucu şu an bunları kullanmaz.
istek = {
    "islem": "kitap_ekle",
    "kitap_adi": "Python",
    "yazar": "Ahmet"
}

# İsteği JSON formatında sunucuya gönderir.
socket.send_json(istek)

# Sunucudan gelecek JSON yanıtını bekler ve alır.
cevap = socket.recv_json()

# Sunucunun yanıtını ekrana yazdırır.
print(cevap)