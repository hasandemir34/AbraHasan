from PyQt5 import QtWidgets
import sys

from main import Ui_MainWindow #designerdan alıp yaptığımız kısım burda kullanmak için. paket kullanımı gibi düşün


#tasarımda bir değişiklik yapıp terminalden aynı komutu çalıştırınca main.py değişir. bu yüzden asla main.py içine kod yazmayız!!!

class myApp(QtWidgets.QMainWindow):
    def __init__ (self):
        #Pencere ekranda açıldığı an otomatik çalışan ilk fonksiyondur. Pencerenin ayarları burada yapılır.
        super().__init__()
        self.ui=Ui_MainWindow() # .ui ile diğer kısımdaki form eklentilerini kullanıcam
        self.ui.setupUi(self) #tasarımı çalıştırması için
        
        self.ui.toplaButton.clicked.connect(self.hesapla)


    def hesapla(self):
        sender=self.sender().text() #bununla tıklanınca buraya gelen bildirime bakıyoruz ve bu butonun textini döndürüyor.
        result=0
        if sender == 'TOPLAM': #buton üstünde yazan yazıya bakıyoruz burada
            result = int(self.ui.txtsayi1.text()) + int(self.ui.txtsayi2.text())
        self.ui.sonuc.setText('sonuç: '+ str(result))

'''   

        def hesapla(self):
            sender = self.sender() # Tıklanan butonun kendisini alıyoruz
            result = 0
            if sender == self.ui.toplaButton:   # Yazısına değil, buton nesnesine bakıyoruz
                result = int(self.ui.txtsayi1.text()) + int(self.ui.txtsayi2.text())
            self.ui.sonuc.setText('sonuç: ' + str(result))


'''

def app():
    app = QtWidgets.QApplication(sys.argv)
    win = myApp()
    win.show()
    sys.exit(app.exec_())

app()