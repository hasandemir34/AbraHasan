import sys  #Programın işletim sistemiyle konuşmasını sağlar;
from PyQt5 import QtWidgets #Buton, etiket, metin kutusu gibi temel arayüz parçalarının bulunduğu ana modülü getirir.
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolTip #Arayüz uygulamasının motorudur
from PyQt5.QtGui import QIcon  #yılan iconu koymak için


class MyWindow(QMainWindow):
    def __init__(self):#ilk başlayan kodlar burda demek 
        super().__init__()#kalıtımın alınmasını sağlar ve aşağıda hazır olarak kullancaz.

        self.setWindowTitle("hasan ilk deneme") #ekran ismi ataması
        self.setGeometry(200,200,500,500) #pencere boyutu
        self.setWindowIcon(QIcon('yılan.jpg'))
        self.setToolTip("ilk deneme mouse yazısı") #mouse bi yerde durunca cıkacak yazıyı ayarlıyor.
        self.UnitUI() #diğer eklentileri başlatcak ilk zaman


    def UnitUI(self):
        self.lblName=QtWidgets.QLabel(self)
        self.lblName.setText("adınız")
        self.lblName.move(50,30)
        
        
        self.lblSurname=QtWidgets.QLabel(self)
        self.lblSurname.setText("Soyadınız")
        self.lblSurname.move(50,50)
        
        self.txtSurname=QtWidgets.QLineEdit(self)
        self.txtSurname.move(130,50)
        self.txtSurname.resize(100,50) #metin alınan kutunun boyutu.

        self.lbl_result=QtWidgets.QLabel(self)
        self.lbl_result.resize(150,100) #yazı gelecek kısmın boyutunu ayarlıyom. ilki genişlik, ikincisi yükseklik.
        self.lbl_result.move(120,100)
    
       
        self.btnSave=QtWidgets.QPushButton(self)
        self.btnSave.move(250,50)
        self.btnSave.setText("onay")
        self.btnSave.clicked.connect(self.tikladi)


    def tikladi(self):  #fon içinde fonk yapabilirim ve bu sayede window fonkunun elemanlarına erişebilirim.
        print("kayıt edildi. surname: "+ self.txtSurname.text())  #girilen soyadını ekrana basıyorum.
        self.lbl_result.setText("soyadın reis: " + self.txtSurname.text())


def vindow():
    app= QApplication(sys.argv)
    win=MyWindow()
    win.show()
    sys.exit(app.exec())#çarpıya tıklanırsa çıkış başlar aga


vindow()