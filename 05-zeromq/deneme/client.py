import zmq
import sys 

from PyQt5.QtWidgets import QMessageBox
from PyQt5 import QtWidgets
from deneme import Ui_MainWindow
from PyQt5.QtCore import QThread, pyqtSignal #sinyaller için kullancam


class isci(QThread):
    cevap_geldi = pyqtSignal(dict)
    hata_geldi = pyqtSignal(str)

    def __init__(self, istek): 
        super().__init__() 
        self.istek = istek 


#emit() = Sinyali gönder.
#connect() = Sinyali karşılayacak fonksiyona bağla.

    def run (self):
        context = zmq.Context()
        socket = context.socket(zmq.REQ)

        try:
            socket.connect("tcp://127.0.0.1:5555")
            socket.send_json(self.istek)
            cevap = socket.recv_json()
            print("istemci hazır bekliyor.")

            self.cevap_geldi.emit(cevap)


        except Exception as hata:
            self.hata_geldi.emit(str(hata))

        finally:
            socket.close()  
            context.term() #zeromq ortamı kapatılıyor en sonda


#BURAYA KADAR ZEROMQ KISMIYDI. ŞİMDİ TASARIM KISMI İLE BAĞLANTI YERİNİ YAPCAM.


class pencere(QtWidgets.QMainWindow):
     
    def __init__(self):
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)


        self.isciler = []
        self.ui.btnkapat.clicked.connect(self.close)
        self.ui.btnListele.clicked.connect(self.listele)



    def istekGonder(self,istek,basarili_olursa):

        worker=isci(istek)#işi yolladık
        worker.cevap_geldi.connect(basarili_olursa)#istek göndere istek yollayanın başarılı olması halindeki durumu 
        worker.hata_geldi.connect(self.hataGoster)

        worker.finished.connect(lambda: self.isciler.remove(worker)) #işi biten isciyi listeden çıkartır. 
                                                                    #listeden bak tamamen değil.
            #.finished ile kapandığında sinyal üretilir
            #lambda ile yerinde küçük fonk tanımlamak için. lambda olmasaydı kod okunurken worker direkt silinir ve kullanılmazdı. bu yüzden paketleme
            # gibi düşünebilirsin onu 
                
        worker.finished.connect(worker.deleteLater)
        #worker.deleteLater: Qt'ye bu nesneyi uygun zamanda silmesini söyler.                                          
        self.isciler.append(worker)
        worker.start()
        
#Python'da True, JSON'da true kullanılır.

    def listele(self):

        istek={
            "islem":"listele"
        }

        self.istekGonder(istek,self.verilerigoster)


    def verilerigoster(self,cevap):

        if "hata" in cevap:
            self.hataGoster(cevap["hata"])
            return

        hesaplar=cevap.get("hesaplar")# get var Çünkü "hesaplar" anahtarı bulunamazsa hata vermek yerine None döndürür.
        if not isinstance(hesaplar, list): #isinstance() bir değişkenin belirli bir veri tipinde olup olmadığını kontrol eder. hesaplar liste mi diyoruz not ile olumsuzu
            self.hataGoster("Sunucudan geçerli hesap listesi alınamadı.")
            return

        sutunlar = [
                    ("id", "ID"),
                    ("hesap_no", "Hesap No"),
                    ("bakiye", "Bakiye")
                ]
        
        tablo=self.ui.tablelistele

        #yukarda yazan tek satır kod alttakinin kısaltılmış halidir.
        # basliklar = []
        # for anahtar, baslik in sutunlar:
        #     basliklar.append(baslik)
        # tablo.setHorizontalHeaderLabels(basliklar)
        

        tablo.setColumnCount(len(sutunlar))
        tablo.setHorizontalHeaderLabels([baslik for _ , baslik in sutunlar]) #kolonlar oluştuktan sonra yazılmalı
        tablo.setColumnWidth(0, 50)            #Buradaki _, ilk değeri kullanmayacağımızı ifade ediyor.
        tablo.setColumnWidth(1, 230)
        tablo.setColumnWidth(2, 150)
        tablo.setRowCount(len(hesaplar))
        tablo.verticalHeader().setVisible(False)#soldaki 1 2 3 kapadım


        #gelen verileri tabloya yazdığımız kısım
        for satir, kisi in enumerate(hesaplar):  
            for sutun, (alan, _) in enumerate(sutunlar):
                tablo.setItem(satir, 
                              sutun, 
                              QtWidgets.QTableWidgetItem(str(kisi.get(alan, ""))))

    def hataGoster(self, mesaj):
        QtWidgets.QMessageBox.critical(self, "Bağlantı hatası", mesaj)



def app():
    app=QtWidgets.QApplication(sys.argv)
    win=pencere()
    win.show()
    sys.exit(app.exec())

app()
