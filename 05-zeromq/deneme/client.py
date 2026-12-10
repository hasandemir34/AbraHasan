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



    def istekGonder(self,istek,basari):

        worker=isci(istek)
        worker.cevap_geldi.connect(basari)
        worker.hata_geldi.connect(self.hataGoster)

        worker.finished.connect(lambda: self.isciler.remove(worker))
                
        worker.finished.connect(worker.deleteLater)                                               
        self.isciler.append(worker)
        worker.start()
        

    def listele(self):

        istek={
            "islem":"listele"
        }

        self.istekGonder(istek,self.verilerigoster)


    def verilerigoster(self,cevap):

        if "hata" in cevap:
            self.hataGoster(cevap["hata"])
            return

        hesaplar=cevap.get("hesaplar")
        if not isinstance(hesaplar, list):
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
        tablo.setHorizontalHeaderLabels([baslik for _ , baslik in sutunlar])
        tablo.setColumnWidth(0, 50)
        tablo.setColumnWidth(1, 230)
        tablo.setColumnWidth(2, 150)
        tablo.setRowCount(len(hesaplar))
        tablo.verticalHeader().setVisible(False)

        for satir, kisi in enumerate(hesaplar):
                    for sutun, (alan, _) in enumerate(sutunlar):
                        tablo.setItem(satir, sutun, QtWidgets.QTableWidgetItem(str(kisi.get(alan, ""))))

    def hataGoster(self, mesaj):
        QtWidgets.QMessageBox.critical(self, "Bağlantı hatası", mesaj)



def app():
    app=QtWidgets.QApplication(sys.argv)
    win=pencere()
    win.show()
    sys.exit(app.exec())

app()
