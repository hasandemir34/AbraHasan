import sys
from PyQt5 import QtWidgets
from listeform import Ui_MainWindow  #tasarım burada
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import QInputDialog #kullanıcıdan veri almak için gerekli.




class pencerem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)
        #loadstudent
        self.loadStudent()

        self.ui.btnAdd.clicked.connect(self.addfonk)
        self.ui.btnClear.clicked.connect(self.clearfonk)
        self.ui.btnSort.clicked.connect(self.sıralama)
        self.ui.btnExit.clicked.connect(self.cikis)


    def loadStudent(self):
        self.ui.listitem.addItems(["hasan demir","ahmet yiğit","önder murat"])
        self.ui.listitem.setCurrentRow(0)#default olarak seçili gelen satır


    def cikis(self):
        quit()  #sistemi direkt kapatıcak.


    def addfonk(self):

        dialog = QInputDialog(self)
        dialog.setWindowTitle("Öğrenci Ekle")
        dialog.setLabelText("Öğrencinin adını ve soyadını girin:")
        dialog.setInputMode(QInputDialog.TextInput) #hangi veriyi alacağım text mesela bu

        #bununla da direkt veri alabiliyorum ancak bu default geliyor üzerinde işlemler yapabilmem için sınıftan nesne türetcem.
        # text, ok = QInputDialog.getText(self, "Öğrenci Ekle", "Öğrencinin adını girin:")#kullanıcıdan veri almak için.
        #                         #getInt ile tam sayı alırım
        # if ok and text:  # Kullanıcı "OK" dediyse ve kutu boş değilse
        #     self.ui.listitem.addItem(text)
        
        # Kutunun boyutunu ayarla (Genişlik, Yükseklik)
        dialog.resize(300, 200)
        dialog.setTextValue("isim soyisim")
        dialog.setOkButtonText("Ekle")
        if dialog.exec_() == QInputDialog.Accepted:
            text = dialog.textValue()
            if text:
                self.ui.listitem.addItem(text)



        #kullanıcıya  açılır menüden bir tanesini seçtirmek için açılan ekran.
        # bolumler = ["Bilgisayar", "Elektrik", "Makine"]
        # secim, ok = QInputDialog.getItem(self, "Bölüm Seç", "Bölümünüz:", bolumler, 0, False)

        # if ok and secim:
        #     print("Seçilen bölüm:", secim)


    
    def clearfonk(self):
        self.ui.listitem.clear()


    def sıralama(self):
        self.ui.listitem.sortItems()#hazır fonk. direkt alfabeye göre sıralıyor.
        

def app():
    app=QtWidgets.QApplication(sys.argv)
    win=pencerem()
    win.show()
    sys.exit(app.exec())

app()
