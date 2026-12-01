import sys  #Programın işletim sistemiyle konuşmasını sağlar;
from PyQt5 import QtWidgets #Buton, etiket, metin kutusu gibi temel arayüz parçalarının bulunduğu ana modülü getirir.
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolTip,QMessageBox #Arayüz uygulamasının motorudur
from PyQt5.QtGui import QIcon  #yılan iconu koymak için


class pencerem(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("hesap makinesi")
        self.setGeometry(200,200,600,400)
        self.eklentiler()
        self.setWindowIcon(QIcon("yılan.jpg"))


    def carpma(self):

        try: 
         # 1. Kutulardaki yazıyı al ve sayıya (int) çevir
            sayi1 = int(self.text1.text())
            sayi2 = int(self.text2.text())
         # 2. Çarpma işlemini yap
            sonuc = sayi1 * sayi2
        # 3. Sonucu tekrar yazıya (str) çevirip ekrana bas
            self.sonucLabel.setText("Sonuç: " + str(sonuc))
        except:
            #qmessage ile ekrana mesaj yazdırıyorum.
            QMessageBox.warning(self, "Hatalı Giriş", "Reis lütfen sadece sayı gir, metin girme!")
            self.sonucLabel.setText("Sonuç: Hatalı giriş yapıldı!")
    

    def eklentiler(self):


        self.sonucLabel = QtWidgets.QLabel(self)
        self.sonucLabel.setText("Sonuç: ")
        self.sonucLabel.move(120, 170)
        self.sonucLabel.resize(200, 30) # Sonuç uzun olursa kesilmesin diye genişlettik


        self.ilk=QtWidgets.QLabel(self)
        self.ilk.setText("ilk sayı: ")
        self.ilk.move(50,50)

        self.text1=QtWidgets.QLineEdit(self)
        self.text1.move(120,50)


        self.iki=QtWidgets.QLabel(self)
        self.iki.setText("ikinci sayı: ")
        self.iki.move(50,90)
        
        self.text2=QtWidgets.QLineEdit(self)
        self.text2.move(120,90)


        self.carpmaButon=QtWidgets.QPushButton(self)
        self.carpmaButon.setText("ÇARP")
        self.carpmaButon.move(120,130)
        self.carpmaButon.clicked.connect(self.carpma)



    



def vindow():
    app= QApplication(sys.argv)
    win=pencerem()
    win.show()
    sys.exit(app.exec())#çarpıya tıklanırsa çıkış başlar aga


vindow()