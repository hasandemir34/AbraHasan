# LAYOUT (YERLEŞİM DÜZENİ) İLE İLGİLİ BÖLÜM

import sys  # Programın işletim sistemiyle iletişim kurmasını ve düzgün kapanmasını sağlar.
from PyQt5 import QtWidgets  # Layout ve diğer arayüz araçlarının genel kütüphanesi.
from PyQt5.QtWidgets import QApplication, QWidget, QMainWindow  # Uygulama motoru, boş kutu (Widget) ve ana pencere.
from PyQt5.QtGui import QPalette, QColor  # Kutuları renklendirmek (boya paleti ve renk seçimi) için gerekli.


# 1. ADIM: RENKLİ KUTU ÜRETME SINIFI
# Normalde QWidget şeffaftır. Layout sınırlarını gözle görebilmek için bu renkli kutu şablonunu yaptık.
class Color(QWidget):
    def __init__(self, color):  # Dışarıdan renk ismi (örn: "red", "blue") alarak çalışır.
        super().__init__()  # QWidget'ın temel özelliklerini miras alıyoruz.
        self.setAutoFillBackground(True)  # Kutunun arka plan rengini göstermesine izin veriyoruz (Bu şart!).
        
        palet = self.palette()  # Kutunun mevcut renk paletini (boya kutusunu) elimize alıyoruz.
        palet.setColor(QPalette.Window, QColor(color))  # Paletin arka planını dışarıdan gelen renge boyuyoruz.
        self.setPalette(palet)  # Boyadığımız yeni paleti kutunun üzerine geri yapıştırıyoruz.


# 2. ADIM: ANA PENCERE VE LAYOUT DÜZENİ
class pencerem(QMainWindow):
    def __init__(self):
        super().__init__()  # QMainWindow'un temel pencere özelliklerini miras alıyoruz.
        self.setGeometry(100, 100, 500, 500)  # Ana pencerenin ekrandaki yeri (100,100) ve boyutu (500x500).

        # --- ALTERNATİF 1: DİKEY SIRALAMA (QVBoxLayout) ---
        # Kutuları alt alta sıralamak istersek bu bloğu kullanırız:
        # layout = QtWidgets.QVBoxLayout()
        # layout.addWidget(Color("red"))
        # layout.addWidget(Color("blue"))
        # layout.addWidget(Color("green"))
        # layout.addWidget(Color("yellow"))

        # --- ALTERNATİF 2: IZGARA / TABLO DÜZENİ (QGridLayout) ---
        # Kutuları satır ve sütun numaralarına (Excel tablosu gibi) göre yerleştirir.
        # Yazım kuralı: addWidget(Eklenecek_Nesne, Satır_No, Sütun_No) -> Saymaya 0'dan başlar!
        layout2 = QtWidgets.QGridLayout()
        layout2.addWidget(Color("red"), 0, 0)     # 0. satır, 0. sütun (En sol üst köşe)
        layout2.addWidget(Color("green"), 1, 0)   # 1. satır, 0. sütun (Kırmızının tam altı)
        layout2.addWidget(Color("blue"), 2, 1)    # 2. satır, 1. sütun (Alt çapraz)
        layout2.addWidget(Color("yellow"), 0, 3)  # 0. satır, 3. sütun (En sağ üst taraf)

        # --- KRİTİK BAĞLANTI ADIMI ---
        # QMainWindow doğrudan bir Layout kabul etmez; içine sadece tek bir ana Widget (kutu) alır.
        widget = QWidget()          # Tüm renkli kutuları taşıyacak boş bir ana taşıyıcı kutu oluşturuyoruz.
        widget.setLayout(layout2)   # Hazırladığımız ızgara düzenini (layout2) bu taşıyıcı kutunun içine yerleştiriyoruz.

        self.setCentralWidget(widget)  # İçinde layout olan bu taşıyıcı kutuyu ana pencerenin tam merkezine oturtuyoruz.


# 3. ADIM: UYGULAMAYI BAŞLATMA MOTORU
def app():
    app = QApplication(sys.argv)  # Arka plandaki arayüz motorunu çalıştırır.
    win = pencerem()              # Tasarladığımız pencereden bir örnek üretir.
    win.show()                    # Pencereyi ekranda görünür yapar.
    sys.exit(app.exec())          # Uygulamayı döngüye sokar, çarpıya basılınca güvenli çıkış yapar.


app()  # Programı başlatan tetikleyici fonksiyon.
