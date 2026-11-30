import sys  #Programın işletim sistemiyle konuşmasını sağlar;
from PyQt5 import QtWidgets #Buton, etiket, metin kutusu gibi temel arayüz parçalarının bulunduğu ana modülü getirir.
from PyQt5.QtWidgets import QApplication, QMainWindow, QToolTip #Arayüz uygulamasının motorudur
from PyQt5.QtGui import QIcon  #yılan iconu koymak için







def vindow():
    app= QApplication(sys.argv)
    win=QMainWindow()


    

    win.setWindowTitle("hasan ilk deneme") #ekran ismi ataması
    win.setGeometry(200,200,500,500) #pencere boyutu
    win.setWindowIcon(QIcon('yılan.jpg'))
    win.setToolTip("ilk deneme mouse yazısı") #mouse bi yerde durunca cıkacak yazıyı ayarlıyor.


    lblName=QtWidgets.QLabel(win)
    lblName.setText("adınız")
    lblName.move(50,30)


    lblSurname=QtWidgets.QLabel(win)
    lblSurname.setText("Soyadınız")
    lblSurname.move(50,50)

    txtSurname=QtWidgets.QLineEdit(win)
    txtSurname.move(130,50)

    def tikladi():  #fon içinde fonk yapabilirim ve bu sayede window fonkunun elemanlarına erişebilirim.
            print("kayıt edildi. surname: "+ txtSurname.text())  #girilen soyadını ekrana basıyorum.


    btnSave=QtWidgets.QPushButton(win)
    btnSave.move(250,50)
    btnSave.setText("onay")
    btnSave.clicked.connect(tikladi)



    
    win.show()
    sys.exit(app.exec_())



vindow()