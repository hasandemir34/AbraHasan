from tableform import Ui_MainWindow
import sys
from PyQt5 import QtWidgets
from PyQt5.QtWidgets import QTableWidgetItem




class pencere(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui=Ui_MainWindow()
        self.ui.setupUi(self)


        self.urunYukleme() #alltaki fonku çağırdık.


    def urunYukleme(self):  #tablomuzun satır ve sütunu ayarlicaz sonra da ürün ekleme yapcaz.


        products = [
            {'name': 'Samsung S5', 'price': 2000},
            {'name': 'Samsung S6', 'price': 3000},
            {'name': 'Samsung S7', 'price': 4000},
            {'name': 'Samsung S8', 'price': 5000}
        ]


        self.ui.tableWidget.setRowCount(len(products))
        self.ui.tableWidget.setColumnCount(2)

        self.ui.tableWidget.setHorizontalHeaderLabels(("isim","fiyat cano"))
        self.ui.tableWidget.setColumnWidth(0,200) #kolon genişliklerini ayarlıyoruz bu şekilde.
        self.ui.tableWidget.setColumnWidth(1,100)


        #products listesinde dolaşıp onu dinamik olarak tabloya yazmak için gerekli kodlar.
        index=0
        for urun in products:
            self.ui.tableWidget.setItem(index,0,QTableWidgetItem(urun["name"]))
            self.ui.tableWidget.setItem(index,1,QTableWidgetItem(str(urun["price"])))

            index+=1


def app():
    app=QtWidgets.QApplication(sys.argv)
    win=pencere()
    win.show()
    sys.exit(app.exec())

app()