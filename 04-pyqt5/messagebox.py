import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QMessageBox
from messageform import Ui_MainWindow  #tasarımı yaptım ve implemente ettim.





class myApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui=Ui_MainWindow() # bu sayede artık self.ui diyerek içerdeki tüm elemanları kullanabilcem.
        self.ui.setupUi(self) #ana dosyadaki setupUi fonkunu çağırıyor ve kullanıyoruz.


        self.ui.btnExit.clicked.connect(self.dialog)

    def dialog(self):
        msg=QMessageBox()
        msg.setText("emin misin?")
        msg.setWindowTitle("kapatma ekranı")

        #alttaki ikon türleri büyük harfle başlamak zorunda onlara dikkat et.
        #msg.setIcon(QMessageBox.Question)
        # msg.setIcon(QMessageBox.Critical)
        msg.setIcon(QMessageBox.Information)
        msg.setStandardButtons(QMessageBox.Yes | QMessageBox.No | QMessageBox.Ignore ) #evet hayır butonu koymazsan default olarak ok butonu çıkar
        # " | " bu işareti kullanarak daha da fazla seçenek sunabilirim
        msg.setDefaultButton(QMessageBox.Yes)#default olan seçenek
        msg.setDetailedText("detaylar...")#tıklayıp açılan pencerede detaylar olur

        msg.buttonClicked.connect(self.popMesaj)


        # msg.setIcon(QMessageBox.warning) bunula tehlike ikonu koycam. üstteki ile ise soru ikonu. bu sayede kullanıcı anlar
        x=msg.exec()
        print(x) #basılan butonun sayısal karşılıklarını terminalde gördüm


    def popMesaj(self,i):#gelen buton sayıları ile işlemler yapcaz. i o yüzden kullanılcak
        print(i.text())

        if i.text() =="&Yes":
            QtWidgets.qApp.quit()  #yese tıklanınca mesaj ekranı kapatılır.






def app(): #klasik satırlar
    app=QtWidgets.QApplication(sys.argv)
    win=myApp()
    win.show()
    sys.exit(app.exec())


app()