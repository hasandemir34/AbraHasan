import zmq
import sys

from PyQt5 import QtWidgets  #Pencere, buton, tablo gibi arayüz elemanları
from kutupform import Ui_MainWindow #Tasarım dosyasından oluşturulan arayüz sınıfı
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtCore import QThread, pyqtSignal #Ana arayüzden bağımsız çalışan iş parçacığı Qthread
                                                # pyqt signal Thread ile arayüz arasında bilgi iletimi

#   WORKER ÇALIŞMA MANTIĞI EKLENMİŞTİ AMA ÇOKLU İŞÇİ ÇALIŞMA MANTIĞI ([]) SONRADAN EKLENDİ TAMAMDIR.

class Worker(QThread): #qthreadden miras alıyoruz.

    #Server'dan başarılı veya normal bir cevap geldiğinde kullanılıyor.
    cevap_geldi = pyqtSignal(dict)  #başşarılı ise bir dict alıyor
    hata_geldi = pyqtSignal(str) #hatalı ise hata mesajı döncek

    def __init__(self, istek): #Burada sınıfın kurucusu bulunuyor.
        #__init__, yeni bir Worker nesnesi oluşturulduğunda otomatik çalışır.
        super().__init__() #miras alınan üst sınıfın işlemlerinin de çalışmasını sağlıyor. 
        self.istek = istek #worker(istek) diyip gönderdiklerinde bu satır ile o isteği içeri alıyoz.

    def run(self):  #QThread başlatıldığında run() metodu çalıştırılır.

        context = zmq.Context()
        socket = context.socket(zmq.REQ)

        try:
            socket.setsockopt(zmq.RCVTIMEO, 5000)  # Yanıt bekleme süresini 5 saniyeyle sınırlar. cevap gelmezse hata fırlatcak
            socket.setsockopt(zmq.SNDTIMEO, 5000) #SNDTIMEO: Mesaj gönderme süresini sınırlar.
            socket.connect("tcp://127.0.0.1:5555")

            socket.send_json(self.istek)  # İsteği JSON biçiminde sunucuya gönderir.
            
            cevap = socket.recv_json()  # Sunucunun JSON yanıtını bekleyip alır.
            
            self.cevap_geldi.emit(cevap) #Burada emit() ile sinyal gönderiyoruz. 
            #Yani Worker diyor ki: "İşlem tamamlandı, cevabı ana arayüze iletiyorum!"

        except zmq.error.Again: #ZeroMQ timeout hatasını yakalar.
            self.hata_geldi.emit("Sunucudan zamanında cevap alınamadı.")  
            
        except Exception as hata: 
            self.hata_geldi.emit(str(hata))  
            
        finally:
            socket.close()  
            context.term() #zeromq ortamı kapatılıyor en sonda
            
            

class pencerem(QtWidgets.QMainWindow): #QMainWindow sınıfından miras alıyor. Yani bu sınıf 
                                    #bir masaüstü uygulaması penceresi oluşturacak.
    def __init__(self):
        super().__init__()#Pencere ekrana gelmeden önce yapılacak ilk hazırlıklar buraya yazılır.
        self.ui=Ui_MainWindow()#Artık tasarımdaki tüm butonlara ve kutulara self.ui.butonAdi diyerek ulaşabilirsin.
        self.ui.setupUi(self)  #buraya kadar hazır parçaları yazdık ve ekledik.

        # self.worker = None #hazır boş nesne oluşturuldu (eski yöntem tek tek)
        self.workers = [] #birden fazla işçi aynı anda çalışsın istiyorum.
        self.ui.verigiris.setPlaceholderText("Kitap adı, yazar, stok")

        self.ui.btncikis.clicked.connect(self.close)#kapatma butonu
        self.ui.btnListele.clicked.connect(self.listele)
        self.ui.btnArama.clicked.connect(self.kitap_ara)
        self.ui.btnEkleme.clicked.connect(self.kitap_ekle)
        self.ui.tablokitaplar.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)#?
        self.ui.btnOdunc.clicked.connect(self.odunc_al)
        self.ui.btniade.clicked.connect(self.iade_et)
        self.listele()


#Bu fonksiyon, arka planda çalışacak işçileri (worker) üreten, iş bitince ortalığı temizleyen 
# ve hepsini bir arada tutan merkezi bir kontrol masasıdır.
    def istek_gonder(self, istek, basari_fonksiyonu):
        worker = Worker(istek)
        worker.cevap_geldi.connect(basari_fonksiyonu)
        worker.hata_geldi.connect(self.hata_goster)

        worker.finished.connect(lambda: self.workers.remove(worker))
        worker.finished.connect(worker.deleteLater)# İşçi işini bitirince bilgisayarın RAM 
                                                #belleğinden de kendini tamamen siler (hafıza şişmesini önler).
        self.workers.append(worker)
        worker.start()


    def listele(self):
   
        istek = {
               "islem": "veriListele"  
           }
        
        #    self.worker = Worker(istek)
        #    self.worker.cevap_geldi.connect(self.verileri_goster)#Cevap gelirse → verileri_goster() çalışsın.
        #    self.worker.hata_geldi.connect(self.hata_goster)#Hata gelirse → hata_goster() çalışsın.
        #    self.worker.start()
        self.istek_gonder(istek, self.verileri_goster)

    def kitap_ara(self):#arama isteği gitcek ve içinde de aranacak kelime gidiyo
        arama = self.ui.verigiris.text().strip()
        if not arama:
            self.hata_goster("Aramak için kitap adı veya yazar girin.")
            return

        istek = {
            "islem": "kitapAra",
            "arama": arama,
        }
        # self.worker = Worker(istek)
        # self.worker.cevap_geldi.connect(self.verileri_goster)
        # self.worker.hata_geldi.connect(self.hata_goster)
        # self.worker.start()
        self.istek_gonder(istek, self.verileri_goster)

    def kitap_ekle(self):
        alanlar = [alan.strip() for alan in self.ui.verigiris.text().split(",", 2)]#her kelimenin sonunda eğer boşluk varsa temizler tek satırda
        if len(alanlar) != 3 or not alanlar[0] or not alanlar[1]: #hata kontrol
            self.hata_goster("Kitap adı, yazar ve stok bilgisini virgülle ayırarak girin.")
            return

        try:
            stok = int(alanlar[2])
            if stok < 0:
                raise ValueError
        except ValueError:
            self.hata_goster("Stok sıfır veya daha büyük bir tam sayı olmalıdır.")
            return

        istek = {
            "islem": "kitapEkle",
            "kitapAdi": alanlar[0],
            "kitapYazari": alanlar[1],
            "kitapStok": stok,
        }
        # self.worker = Worker(istek)
        # self.worker.cevap_geldi.connect(self.ekleme_sonucu_goster)
        # self.worker.hata_geldi.connect(self.hata_goster)
        # self.worker.start()
        self.istek_gonder(istek, self.ekleme_sonucu_goster)


    def odunc_al(self):
        satir = self.ui.tablokitaplar.currentRow()
        if satir < 0:
            self.hata_goster("Önce tablodan bir kitap seçin.")
            return

        kitap_id = int(self.ui.tablokitaplar.item(satir, 0).text())
        istek = {"islem": "oduncAl", "kitapid": kitap_id}
        # self.worker = Worker(istek)
        # self.worker.cevap_geldi.connect(self.odunc_sonucu_goster)
        # self.worker.hata_geldi.connect(self.hata_goster)
        # self.worker.start()
        self.istek_gonder(istek, self.odunc_sonucu_goster)


    def iade_et(self):
        satir = self.ui.tablokitaplar.currentRow()
        if satir < 0:
            self.hata_goster("Önce tablodan bir kitap seçin.")
            return

        kitap_id = int(self.ui.tablokitaplar.item(satir, 0).text())
        istek = {"islem": "iadeEt", "kitapid": kitap_id}
        # self.worker = Worker(istek)
        # self.worker.cevap_geldi.connect(self.iade_sonucu_goster)
        # self.worker.hata_geldi.connect(self.hata_goster)
        # self.worker.start()
        self.istek_gonder(istek, self.iade_sonucu_goster)

    def odunc_sonucu_goster(self, cevap):
        if "hata" in cevap:
            self.hata_goster(cevap["hata"])
            return

        QMessageBox.information(self, "Başarılı", cevap["mesaj"])
        self.listele()

    def iade_sonucu_goster(self, cevap):
        if "hata" in cevap:
            self.hata_goster(cevap["hata"])
            return

        QMessageBox.information(self, "Başarılı", cevap["mesaj"])
        self.listele()

    def ekleme_sonucu_goster(self, cevap):
        if "hata" in cevap:
            self.hata_goster(cevap["hata"])
        elif cevap.get("durum") == "basarili":
            QMessageBox.information(self, "Başarılı", cevap["mesaj"])
            self.ui.verigiris.clear()
            self.listele()
            
        else:
            self.hata_goster("Sunucudan geçersiz yanıt alındı.")

    def verileri_goster(self, cevap):
        if "hata" in cevap:
            self.hata_goster(cevap["hata"])
            return

        kitaplar = cevap.get("kitaplar")

        if not isinstance(kitaplar, list):
            self.hata_goster("Kitap listesi geçersiz.")
            return

        for kitap in kitaplar:
            if not isinstance(kitap, dict):
                self.hata_goster("Kitap bilgisi geçersiz.")
                return

        sutunlar = [
            ("kitapid", "ID"),
            ("kitapAdi", "Kitap"),
            ("kitapYazari", "Yazar"),
            ("kitapDurumu", "Durum"),
            ("kitapStok", "Stok"),
        ]

        tablo = self.ui.tablokitaplar
        tablo.setColumnCount(len(sutunlar))
        tablo.setHorizontalHeaderLabels([baslik for _, baslik in sutunlar])
        tablo.setColumnWidth(0, 25)
        tablo.setColumnWidth(1, 180)
        tablo.setColumnWidth(2, 180)
        tablo.setColumnWidth(3, 80)
        tablo.setColumnWidth(4, 30)
        tablo.setRowCount(len(kitaplar))

        for satir, kitap in enumerate(kitaplar):
            for sutun, (alan, _) in enumerate(sutunlar):
                tablo.setItem(satir, sutun, QtWidgets.QTableWidgetItem(str(kitap.get(alan, ""))))

    def hata_goster(self, hata):
        QMessageBox.warning(self, "Hata", hata)


#pencere kapatılırken arka planda çalışan işçileri güvenli şekilde durdurup programın çökmeden kapanmasını sağlar.
    def closeEvent(self, event):#kullanıcı X e basınca oto tetiklenir

        for worker in self.workers:
            worker.quit() #Bitir ve çık" emrini verir (beklemez).
            worker.wait()#işçinin çıkmasını bekler. o çıkınca dükkan kapanır.
        event.accept()#Tüm işçiler güvenli şekilde kapatıldı, şimdi pencerenin kapanmasına izin veriyorum" 
                            #der ve uygulamayı kapatır.



                
def app():
    app=QtWidgets.QApplication(sys.argv)
    win=pencerem()
    win.show()
    sys.exit(app.exec())

app()