
def metinAnalizi(analiz_suresi, kelime_sayisi, encok_gecen, cumle_sayisi, ortalamaHarf):

    with open("rapor.txt", "a", encoding="utf-8") as dosya:

        dosya.write("\n========== METİN ANALİZİ ==========\n")

        dosya.write(f"Toplam kelime sayısı: {kelime_sayisi}\n")

        if encok_gecen:
            kelime, tekrar = encok_gecen[0]
            dosya.write(f"En çok kullanılan kelime: {kelime} ({tekrar} kez)\n")
        else:
            dosya.write("Metinde kelime bulunamadı.\n")

        dosya.write(f"Cümle sayısı: {cumle_sayisi}\n")
        dosya.write(f"Ortalama kelime uzunluğu: {ortalamaHarf}\n")
        dosya.write(f"Analiz süresi: {analiz_suresi:.6f} saniye\n")


def metinEkleme(zaman):

    with open("rapor.txt", "a", encoding="utf-8") as dosya:

        dosya.write("\n========== METİN EKLEME ==========\n")
        dosya.write("Metin başarıyla dosyaya eklendi.\n")
        dosya.write(f"İşlem süresi: {zaman:.6f} saniye\n")


def metinOkuma(zaman):

    with open("rapor.txt", "a", encoding="utf-8") as dosya:

        dosya.write("\n========== METİN OKUMA ==========\n")
        dosya.write("TXT dosyası okundu.\n")
        dosya.write(f"İşlem süresi: {zaman:.6f} saniye\n")


def kelimeArama(aranan, tekrar, zaman):

    with open("rapor.txt", "a", encoding="utf-8") as dosya:

        dosya.write("\n========== KELİME ARAMA ==========\n")
        dosya.write(f"Aranan kelime: {aranan}\n")
        dosya.write(f"Eşleşme sayısı: {tekrar}\n")
        dosya.write(f"Arama süresi: {zaman:.6f} saniye\n")


def kelimeDegistirme(degisecek, yenisi, degisimSayisi, zaman):

    with open("rapor.txt", "a", encoding="utf-8") as dosya:

        dosya.write("\n========== KELİME DEĞİŞTİRME ==========\n")
        dosya.write(f"Eski kelime: {degisecek}\n")
        dosya.write(f"Yeni kelime: {yenisi}\n")
        dosya.write(f"Değiştirilen kelime sayısı: {degisimSayisi}\n")
        dosya.write(f"Değiştirme süresi: {zaman:.6f} saniye\n")
