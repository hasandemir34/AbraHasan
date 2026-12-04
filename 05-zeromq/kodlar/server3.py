import zmq
import signal#ctrl+c ile kapama için gerekli
signal.signal(signal.SIGINT, signal.SIG_DFL)

# ZeroMQ ile mesajlaşmak için gerekli ortamı oluşturur.
context = zmq.Context()

# REP soketi: istemciden istek alır ve ona yanıt verir.
socket = context.socket(zmq.REP)

# Sunucuyu kendi bilgisayarımızda 5555 portunda dinlemeye başlatır.
socket.bind("tcp://127.0.0.1:5555")

print("Sunucu hazır...")

# Sunucu durdurulana kadar istemcilerden istek bekler.
while True:

    # İstemciden gelen JSON mesajını Python sözlüğüne çevirir.
    veri = socket.recv_json()

    # İsteğin hangi kitap işlemini istediğini alır.
    islem = veri["islem"]

    # İstek kitap arama ise bu sabit başarı yanıtını hazırlar.
    if islem == "kitap_ara":

        cevap = {
            "durum": "basarili",
            "mesaj": "Kitap arama işlemi yapıldı"
        }

    # İstek kitap ekleme ise bu sabit başarı yanıtını hazırlar.
    elif islem == "kitap_ekle":

        cevap = {
            "durum": "basarili",
            "mesaj": "Kitap ekleme işlemi yapıldı"
        }

    # İstek kitapları listeleme ise bu sabit başarı yanıtını hazırlar.
    elif islem == "kitap_listele":

        cevap = {
            "durum": "basarili",
            "mesaj": "Kitap listeleme işlemi yapıldı"
        }

    # İstek kitap silme ise bu sabit başarı yanıtını hazırlar.
    elif islem == "kitap_sil":

        cevap = {
            "durum": "basarili",
            "mesaj": "Kitap silme işlemi yapıldı"
        }

    # İşlem adı tanınmıyorsa başarısız yanıt hazırlar.
    else:

        cevap = {
            "durum": "basarisiz",
            "mesaj": "Bilinmeyen işlem!"
        }

    # Hazırlanan yanıtı JSON olarak istemciye gönderir.
    socket.send_json(cevap)