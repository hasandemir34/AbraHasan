import sys
from PyQt5 import QtWidgets
from radiobuttonform import Ui_MainWindow #tasarımdan gelen dönüşmüş py dosyasından tasarımı çekiyorum



class pencerem(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self) #ana tasarımdan setupui isimli fonku çağırıyorum.

        self.ui.radturkey.setChecked(True)#bu ikisi default olarak seçili gelmesi için
        self.ui.radorta.setChecked(True)
    
        self.ui.radturkey.toggled.connect(self.onClickedUlke)
        self.ui.radamerika.toggled.connect(self.onClickedUlke)
        self.ui.radalmanya.toggled.connect(self.onClickedUlke)

        self.ui.radorta.toggled.connect(self.onClickedOkul)
        self.ui.radlise.toggled.connect(self.onClickedOkul)
        self.ui.raduni.toggled.connect(self.onClickedOkul)

        self.ui.butonulke.clicked.connect(self.selectedulke)
        self.ui.butonokul.clicked.connect(self.selectedokul)


    def onClickedOkul(self):
        rb=self.sender()
        if rb.isChecked():
            print("seçilen okul cano: "+rb.text())



    def onClickedUlke(self):
        rb=self.sender()
        if rb.isChecked():
            print("seçilen ülke cano: "+rb.text())


    def selectedulke(self):
        items=self.ui.groupBoxulke.findChildren(QtWidgets.QRadioButton)
        for a in items:
            if a.isChecked():
                self.ui.lblulke.setText(a.text())


    def selectedokul(self):
        items=self.ui.groupBoxEgitim.findChildren(QtWidgets.QRadioButton)
        for a in items:
            if a.isChecked():
                self.ui.lblokul.setText(a.text())

    

def app():
    app=QtWidgets.QApplication(sys.argv)
    win=pencerem()
    win.show()
    sys.exit(app.exec())

app()