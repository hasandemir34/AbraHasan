import sys
from PyQt5 import QtWidgets
from comboboxform import Ui_MainWindow #tasarımı koddan çekiyoruz.
from PyQt5.QtWidgets import QMessageBox  # 1. Uyarı kutusu aracını buraya ekledik




class myApp(QtWidgets.QMainWindow): #hazırladığımız tasarımı kullanmak için yazdık
    def __init__(self):
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)  #buraya kadar hazır parçaları yazdık ve ekledik.

        self.ui.cbsehirler.addItem("erzurum") #direkt combo box içerisine eleman ekliyoruz bu sayede.
        self.ui.cbsehirler.addItem("ankara")
        combo=self.ui.cbsehirler #direkt kimliğini combi içerisine aldım.
        combo.addItem("sakarya")
        combo.addItem("istanbul")
        # combo.addItems(["rize","trabzon","bitlis"])

        self.ui.btnloaditem.clicked.connect(self.LoadItem) #butonu fonka bağladık
        self.ui.btngetitem.clicked.connect(self.Getitem) #butonu fonka bağladık
        self.ui.btnclear.clicked.connect(self.clearzaman)
        
    def LoadItem(self):
        sehirler = ["rize", "trabzon", "bitlis"]
        yeni_eklenen_var_mi = False  # Başta yeni bir şey eklemedik diye not alıyoruz

        for sehir in sehirler:
            if self.ui.cbsehirler.findText(sehir) == -1:
                self.ui.cbsehirler.addItem(sehir)
                yeni_eklenen_var_mi = True  # En az bir şehir eklendiyse bunu True yap

        # Kontrol zamanı:
        if yeni_eklenen_var_mi:
            # 2. Yükleme bittiğine göre butonu artık tıklanamaz (gri) yapıyoruz:
            self.ui.btnloaditem.setEnabled(False)
        else:
            # 3. Eğer listede hepsi zaten varsa uyarı penceresi çıkarıyoruz:
            QMessageBox.warning(self, "Uyarı", "Bu şehirler zaten listede mevcut!")

    def Getitem(self):
        print(self.ui.cbsehirler.currentText())
        print(self.ui.cbsehirler.currentIndex())

    def clearzaman(self):
        self.ui.cbsehirler.clear()
        # 4. Liste temizlendiği için "Load Item" butonunu tekrar aktif (tıklanabilir) yapıyoruz:
        self.ui.btnloaditem.setEnabled(True)


def app():
    app=QtWidgets.QApplication(sys.argv) #bunlarda yine ezber ve hazır parçalar.
    win=myApp()
    win.show()
    sys.exit(app.exec()) #bununla da kapanışı yapıyorum.

app()