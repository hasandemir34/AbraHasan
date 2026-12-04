
import sys
import zmq

from PyQt5 import QtWidgets
from PyQt5.QtCore import QThread, pyqtSignal
from listeleform import Ui_MainWindow


# Arka planda ZeroMQ işlemini yapacak sınıf
class Worker(QThread):

    cevap = pyqtSignal(dict)

    def run(self):

        context = zmq.Context()
        socket = context.socket(zmq.REQ)

        try:
            socket.connect("tcp://127.0.0.1:5555")

            socket.send_json({"islem": "veriGetir"})

            gelen = socket.recv_json()

            self.cevap.emit(gelen)

        finally:
            socket.close()
            context.term()


# Ana pencere
class MyApp(QtWidgets.QMainWindow):

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.btnlistele.clicked.connect(self.veriGetir)
        self.ui.btnkapat.clicked.connect(self.close)

    def veriGetir(self):

        self.worker = Worker()

        self.worker.cevap.connect(self.ekranaYaz)

        self.worker.start()

    def ekranaYaz(self, veri):

        print(veri)


# Programı başlat
uygulama = QtWidgets.QApplication(sys.argv)

pencere = MyApp()
pencere.show()

sys.exit(uygulama.exec())
