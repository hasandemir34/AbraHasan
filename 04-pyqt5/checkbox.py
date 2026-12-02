import sys
from PyQt5 import QtWidgets 
from _checkboxForm import Ui_MainWindow # bu ui ismi hazır geliyor dosya içinde
#designerda yaptığımız tasarımın py uzuantılı halini import ediyoz. aynı klasörde olmalı


class myApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()


        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.cbSinema.stateChanged.connect(self.show_state)
        self.ui.cbKitap.stateChanged.connect(self.show_state)
        self.ui.cbSpor.stateChanged.connect(self.show_state)

        self.ui.buton.clicked.connect(self.getAll)



    def getAll(self):
        result=" "
        #items ile centralwidget ekranı altındaki tüm checkboxları topluyorum direkt olarak.
        #groupbox veya frame ekleyerek 
        items=self.ui.centralwidget.findChildren(QtWidgets.QCheckBox)
        for a in items:
            if a.isChecked(): 
                result+=a.text()+"\n"
            self.ui.lblResult.setText(result)  
                
            



    def show_state(self,value):
        cb=self.sender()
        print(cb.text())
        print(value) #2 ya da 0 dönüyor. tıklanmış ise 2 kapatılırsa 0 olcak
        print(cb.isChecked())



        #alttakiler ile tek tek almak yerine direkt gönderen kişiyi belirleyip ona göre bir çıktı vercem.
        # print(value)
        # print(self.ui.cbSinema.isChecked()) #tıklanmış ise true, boşaltılır ise false döner
        # print(self.ui.cbSinema.text()) #checkbox içeriğini yazdırır



def app():  #bu satırlar hep sabit ona göre kullanıcam
    app=QtWidgets.QApplication(sys.argv)
    win=myApp()
    win.show()
    sys.exit(app.exec())

app()