import sys
from PyQt5 import QtWidgets 
from _checkboxForm import Ui_MainWindow # bu ui ismi hazır geliyor dosya içinde
#designerda yaptığımız tasarımın py uzuantılı halini import ediyoz. aynı klasörde olmalı


class myApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()


        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)



def app():  #bu satırlar hep sabir ona göre kullanıcam
    app=QtWidgets.QApplication(sys.argv)
    win=myApp()
    win.show()
    sys.exit(app.exec())

app()