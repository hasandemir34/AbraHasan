
import zmq
import json  # Bu dosyada kullanılmıyor; JSON işlemlerini ZeroMQ metotları yapıyor.
import sys

from PyQt5 import QtWidgets  # PyQt pencere ve uygulama bileşenleri.
from PyQt5.QtCore import QThread, pyqtSignal  # Arka plan iş parçacığı ve sinyaller.

from listeleform import Ui_MainWindow  # Tasarım dosyasından oluşturulan arayüz sınıfı.


# --------------------------------
# ZERO MQ THREAD
# --------------------------------

class ZMQWorker(QThread): #mutfak Peki neden QThread parantez içerisinde? Çünkü bu sınıfın PyQt5'in thread özelliklerini kullanmasını istiyoruz.

    cevap_geldi = pyqtSignal(dict)  # Sunucu yanıtını sözlük olarak ana arayüze iletir. telsiz1
    hata_geldi = pyqtSignal(str)  # Hata mesajını metin olarak ana arayüze iletir.  telsiz2

    def __init__(self, istek): # __init__  Python'da bir sınıftan yeni bir nesne ürettiğinizde otomatik olarak ilk çalışan fonksiyondur. Kuryeyi işe çağırdığınız andır.
        super().__init__()  # QThread sınıfını başlatır. ezmediğimizi ve ana sınıfı kullanacağımızdan bahseder. 
        self.istek = istek  # Gönderilecek isteği iş parçacığında saklar.siparişi kuryenin kendi cebine (self) koyuyoruz. Böylece run(self) metodu çalıştığında kurye elini cebine atıp self.istek diyerek o paketi çıkarabilir ve sunucuya gönderebilir.

    def run(self): # İşçinin asıl çalıştığı yerdir. Sunucuya bağlanır, isteği atar, cevabı alır

        context = zmq.Context()  # ZeroMQ mesajlaşma bağlamını oluşturur.
        socket = context.socket(zmq.REQ)  # İstek gönderip yanıt bekleyen soketi oluşturur.

        try:
            socket.setsockopt(zmq.RCVTIMEO, 5000)  # Yanıt bekleme süresini 5 saniyeyle sınırlar. cevap gelmezse hata fırlatcak
            socket.setsockopt(zmq.SNDTIMEO, 5000)  # İstek gönderme süresini 5 saniyeyle sınırlar.

            socket.connect("tcp://127.0.0.1:5555")  # Aynı bilgisayardaki 5555 portuna bağlanır.

            socket.send_json(self.istek)  # İsteği JSON biçiminde sunucuya gönderir.

            cevap = socket.recv_json()  # Sunucunun JSON yanıtını bekleyip alır.

            self.cevap_geldi.emit(cevap)  # Yanıtı ilgili arayüz metoduna iletir.

        except zmq.error.Again: #ZeroMQ timeout hatasını yakalar.
            self.hata_geldi.emit("Sunucudan zamanında cevap alınamadı.")  # Zaman aşımını bildirir. Buradaki emit kelimesini sinyali yaymak/göndermek olarak düşünebilirsin.

        except Exception as hata: #Diğer beklenmeyen hataları yakalar.
            self.hata_geldi.emit(str(hata))  # Diğer hataları metin olarak arayüze iletir.

        finally:
            socket.close()  # Soketi her durumda kapatır.
            context.term()  # ZeroMQ bağlamını sonlandırır.


# --------------------------------
# ANA UYGULAMA
# --------------------------------

class myApp(QtWidgets.QMainWindow):#garson

    def __init__(self):
        super().__init__()  # Ana pencere sınıfını başlatır.

        self.ui = Ui_MainWindow()  # Arayüz tasarım sınıfından nesne oluşturur.
        self.ui.setupUi(self)  # Arayüz elemanlarını ana pencereye yerleştirir.

        self.worker = None  # Başlatılacak ZeroMQ iş parçacığına referans tutar.

        self.ui.btnlistele.clicked.connect(self.veriGetir)  # Listele düğmesini istek metoduna bağlar.
        self.ui.btnkapat.clicked.connect(self.kapatma)  # Kapat düğmesini pencere kapatma metoduna bağlar.

    # --------------------------------
    # KİTAPLARI GETİR
    # --------------------------------

    def veriGetir(self):

        istek = {
            "islem": "veriGetir"  # Sunucuya hangi işlemin istendiğini bildirir.
        }  # Sunucuya gönderilecek isteği hazırlar.

        self.worker = ZMQWorker(istek)  # İstek için arka plan iş parçacığını oluşturur.yeni bir işçi çağrılır ve eline sipariş (istek) verilir.

        self.worker.cevap_geldi.connect(self.cevabiGoster)  # Yanıt sinyalini gösterme metoduna bağlar.
        self.worker.hata_geldi.connect(self.hataGoster)  # Hata sinyalini hata gösterme metoduna bağlar.

        self.worker.start()  # Ağ işlemini arayüzü bloke etmeden başlatır. işçiye başla komutu verildi
            #start() çalışınca QThread kendi çalışma akışında run() fonksiyonunu çalıştırır.

    # --------------------------------
    # GELEN CEVABI GÖSTER
    # --------------------------------

    def cevabiGoster(self, cevap):

        print("Sunucudan gelen cevap:")  # Yanıt başlığını terminale yazdırır.
        print(cevap)  # Sunucudan gelen veriyi terminale yazdırır.
        print("*"*50)

    # --------------------------------
    # HATA GÖSTER
    # --------------------------------

    def hataGoster(self, hata):

        print("HATA:", hata)  # Hata bilgisini terminale yazdırır.

    # --------------------------------
    # PROGRAMI KAPAT
    # --------------------------------

    def kapatma(self):

        print("Program kapatılıyor...")  # Kapanış mesajını terminale yazdırır.
        self.close()  # Ana pencereyi kapatır.


# --------------------------------
# PROGRAMI BAŞLAT
# --------------------------------

def app():

    uygulama = QtWidgets.QApplication(sys.argv)  # PyQt uygulamasını başlatır.

    win = myApp()  # Ana pencere nesnesini oluşturur.
    win.show()  # Pencereyi ekranda gösterir.

    sys.exit(uygulama.exec())  # Olay döngüsünü çalıştırır ve çıkış koduyla kapanır.


if __name__ == "__main__":
    app()  # Dosya doğrudan çalıştırıldığında uygulamayı başlatır.
